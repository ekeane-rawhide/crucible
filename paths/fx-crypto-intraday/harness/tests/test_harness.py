import json, os, sys, tempfile, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from paper.broker import PaperAccount
from paper.engine import Engine
from paper.feed import Bar, ReplayFeed
from paper.llm import LLMGate
from paper.risk import Risk
from paper.strategy import H1Momentum, Strategy

MIN = 60_000
DATA = os.path.join(os.path.dirname(__file__), "..", "..", "data", "BTCUSDT_1m.csv")


def bars(prices, t0=0):
    return [Bar(t0 + i * MIN, p, p, p, p) for i, p in enumerate(prices)]


class Script(Strategy):
    """Returns a scripted target per bar, to test plumbing."""
    def __init__(self, targets): self.t = list(targets); self.seen = []
    def on_bar(self, b):
        self.seen.append(b[-1].ts); return self.t.pop(0) if self.t else 0


def engine(strat, tmp, gate=None, **kw):
    risk = kw.pop("risk", Risk(kill_file=os.path.join(tmp, "KILL")))
    return Engine(strat, risk, gate, os.path.join(tmp, "log.jsonl"), fee_bps=kw.pop("fee", 5.0), slip_bps=kw.pop("slip", 0.0), **kw)


class T(unittest.TestCase):
    def setUp(self): self.tmp = tempfile.mkdtemp()

    def test_cost_math_and_next_open_fill(self):
        # signal at bar0 close -> fills at bar1 OPEN; exit signal at bar2 close -> fills at bar3 open
        bs = [Bar(0, 100, 100, 100, 100), Bar(MIN, 101, 105, 99, 103), Bar(2 * MIN, 103, 103, 103, 103), Bar(3 * MIN, 110, 110, 110, 110)]
        e = engine(Script([1, 1, 0, 0]), self.tmp)
        for b in bs: e.on_bar(b)
        t = e.base.trades[0]
        self.assertEqual((t["entry"], t["exit"]), (101, 110))      # open prices of the NEXT bars, not the signal bar's close
        gross = (110 / 101 - 1) * 1e4
        self.assertAlmostEqual(t["gross_bps"], gross, 6)
        self.assertAlmostEqual(t["net_bps"], gross - 10, 6)         # 5 bps per side

    def test_slippage_hurts_both_ways(self):
        a = PaperAccount("x", fee_bps=0, slip_bps=10)
        a.set_target(1); a.fill_at_open(Bar(0, 100, 100, 100, 100)); a.set_target(0); a.fill_at_open(Bar(MIN, 100, 100, 100, 100))
        self.assertLess(a.trades[0]["net_bps"], -19)                # flat price, 10 bps adverse on each leg

    def test_strategy_sees_only_closed_history(self):
        s = Script([0] * 5); e = engine(s, self.tmp)
        bs = bars([1, 2, 3, 4, 5])
        for b in bs: e.on_bar(b)
        self.assertEqual(s.seen, [b.ts for b in bs])                # called once per bar with that bar last

    def test_kill_switch_flattens_and_stops(self):
        e = engine(Script([1, 1, 1, 1]), self.tmp)
        for b in bars([100, 100, 100]): e.on_bar(b)
        self.assertNotEqual(e.base.side, 0)
        open(os.path.join(self.tmp, "KILL"), "w").close()
        e.on_bar(Bar(3 * MIN, 100, 100, 100, 100))
        self.assertTrue(e.stopped); self.assertEqual((e.base.side, e.gated.side), (0, 0))
        n = len(e.base.trades); e.on_bar(Bar(4 * MIN, 100, 100, 100, 100)); self.assertEqual(len(e.base.trades), n)

    def test_daily_loss_halt(self):
        e = engine(Script([1] * 20), self.tmp, risk=Risk(max_daily_loss_bps=50, kill_file=os.path.join(self.tmp, "KILL")), fee=0.0)
        px = [100, 100, 99, 98, 97, 97, 97, 97]
        for b in bars(px): e.on_bar(b)
        self.assertIsNotNone(e.halt_reason["base"])
        self.assertEqual(e.base.side, 0)                            # flattened by the halt

    def test_llm_can_only_veto(self):
        class Veto:
            def review(self, ctx): return {"action": "veto", "reason": "t", "latency_ms": 1, "error": None}
        e = engine(Script([1, 1, 0, 0, 0]), self.tmp, gate=Veto())
        for b in bars([100, 101, 102, 103, 104]): e.on_bar(b)
        self.assertEqual(len(e.gated.trades), 0); self.assertEqual(len(e.base.trades), 1)
        # no other state differs: the gate never opened a position the rules did not ask for
        self.assertTrue(all(t["side"] == 1 for t in e.base.trades))

    def test_llm_failure_policy(self):
        g = LLMGate(base_url="http://127.0.0.1:9/v1", timeout=0.3, fail_mode="allow")
        d = g.review({"x": 1}); self.assertEqual(d["action"], "allow"); self.assertTrue(d["error"])
        g = LLMGate(base_url="http://127.0.0.1:9/v1", timeout=0.3, fail_mode="veto")
        self.assertEqual(g.review({"x": 1})["action"], "veto")

    @unittest.skipUnless(os.path.exists(DATA), "needs data/BTCUSDT_1m.csv")
    def test_h1_signals_match_backtest_generator(self):
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "scripts"))
        import p3_trades
        df = p3_trades.load(os.path.join(os.path.dirname(DATA)))
        df = df[(df.index >= "2022-03-01") & (df.index < "2022-04-01")]
        want = {int(df.index[i].timestamp() * 1000): s for i, _, s in p3_trades.h1(df)}
        s = H1Momentum(); hist = []; got = {}
        for ts, r in zip(df.index, df.itertuples()):
            hist.append(Bar(int(ts.timestamp() * 1000), r.open, r.high, r.low, r.close))
            tgt = s.on_bar(hist)
            nxt = hist[-1].ts + MIN
            if (nxt // MIN) % 240 == 0 and len(hist) >= 240: got[nxt] = tgt
        common = set(want) & set(got)
        self.assertGreater(len(common), 100)
        self.assertTrue(all(want[k] == got[k] for k in common))

    def test_restart_state_roundtrip(self):
        e = engine(Script([1, 1, 1]), self.tmp)
        for b in bars([100, 101, 102]): e.on_bar(b)
        snap = json.loads(json.dumps(e.snapshot()))
        e2 = engine(Script([]), tempfile.mkdtemp()); e2.restore(snap)
        self.assertEqual((e2.base.side, e2.base.entry, e2.last_ts), (e.base.side, e.base.entry, e.last_ts))


if __name__ == "__main__":
    unittest.main()
