"""Engine: feeds closed bars to the strategy, applies risk, runs TWO paper accounts side by side:
  base  = rules only
  gated = rules + LLM veto on entries (only if a gate is supplied; otherwise identical to base)
so the LLM's contribution is measured against the same signals, not assumed. Append-only JSONL event log."""
import json, os, time
from collections import deque
from datetime import datetime, timezone

from .broker import PaperAccount
from .feed import Bar


class Engine:
    def __init__(self, strategy, risk, gate=None, log_path="logs/run.jsonl", notional=1000.0, fee_bps=5.0, slip_bps=0.0, history=3000):
        self.strategy, self.risk, self.gate = strategy, risk, gate
        self.base = PaperAccount("base", notional, fee_bps, slip_bps)
        self.gated = PaperAccount("gated", notional, fee_bps, slip_bps)
        self.hist = deque(maxlen=history)
        self.day = None
        self.day_start = {}
        self.trades_today = {"base": 0, "gated": 0}
        self.halt_reason = {"base": None, "gated": None}
        self.stopped = False
        self.last_ts = None
        self._stale = False
        os.makedirs(os.path.dirname(log_path) or ".", exist_ok=True)
        self._log = open(log_path, "a", buffering=1)

    def log(self, **e):
        e.setdefault("wall", time.time())
        self._log.write(json.dumps(e) + "\n")

    def warm(self, bars):
        """Load history without trading."""
        for b in bars:
            self.hist.append(b)
            self.last_ts = b.ts

    def on_bar(self, bar):
        if self.stopped:
            return
        a_list = (self.base, self.gated)
        self._stale = False
        for a in a_list:  # orders from the previous bar close fill at THIS bar's open
            for ev in a.fill_at_open(bar):
                if ev["event"] == "trade":
                    self.trades_today[a.name] += 1
                self.log(**ev)
        eq = {a.name: a.mark(bar) for a in a_list}
        self.hist.append(bar)
        self.last_ts = bar.ts
        day = datetime.fromtimestamp(bar.ts / 1000, timezone.utc).date()
        if day != self.day:
            self.day = day
            self.day_start = dict(eq)
            self.trades_today = {"base": 0, "gated": 0}
            self.halt_reason = {"base": None, "gated": None}
        if self.risk.killed():
            self.kill(bar)
            return
        target = int(self.strategy.on_bar(list(self.hist)))
        self.log(event="signal", ts=bar.ts, target=target, close=bar.c, equity=eq)
        for a in a_list:
            why = self.halt_reason[a.name] or self.risk.breach(a, self.day_start[a.name], eq[a.name], self.trades_today[a.name])
            if why and not self.halt_reason[a.name]:
                self.halt_reason[a.name] = why
                self.log(event="risk_halt", ts=bar.ts, account=a.name, reason=why)
            want = 0 if why else target
            if a is self.gated and self.gate and want != 0 and want != a.side and not why:
                ctx = {"ts": bar.ts, "proposed": want, "current": a.side, "last_close": bar.c,
                       "ret_60m_pct": round((bar.c / self.hist[-61].c - 1) * 100, 3) if len(self.hist) > 61 else None,
                       "ret_240m_pct": round((bar.c / self.hist[-241].c - 1) * 100, 3) if len(self.hist) > 241 else None}
                d = self.gate.review(ctx)
                self.log(event="llm", ts=bar.ts, ctx=ctx, **d)
                if d["action"] == "veto":
                    want = 0
            a.set_target(want)

    def kill(self, bar):
        """Flatten both paper accounts immediately at the last close, then stop."""
        for a in (self.base, self.gated):
            a.set_target(0)
            for ev in a.fill_at_open(Bar(bar.ts + 60_000, bar.c, bar.c, bar.c, bar.c)):
                self.log(**ev)
        self.log(event="kill", ts=bar.ts, note="kill file present; flattened at last close and stopped")
        self.stopped = True

    def close(self):
        self._log.close()

    def on_stale(self, ts):
        if self._stale:
            return
        self._stale = True
        for a in (self.base, self.gated):
            a.set_target(0)
        self.log(event="stale_feed", ts=ts, note="no new bars; targeting flat (fills when bars resume)")

    def snapshot(self):
        return {"last_ts": self.last_ts, "base": self.base.snapshot(), "gated": self.gated.snapshot()}

    def restore(self, d):
        self.last_ts = d["last_ts"]
        self.base.restore(d["base"])
        self.gated.restore(d["gated"])
