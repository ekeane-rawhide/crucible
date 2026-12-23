"""Usage:
  python3 cli.py replay --csv ../data/BTCUSDT_1m.csv --start 2024-01-01 --end 2024-02-01 --strategy h1
  python3 cli.py live --strategy h1 [--llm-url http://127.0.0.1:8080/v1 --llm-model local]
  python3 cli.py report logs/run.jsonl
Stop a live run safely:  touch KILL   (flattens both accounts and exits).  PAPER ONLY: this program has no order-placement code."""
import argparse, json, os, sys, time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paper.engine import Engine
from paper.feed import LiveFeed, ReplayFeed
from paper.llm import LLMGate
from paper.report import summarise
from paper.risk import Risk
from paper.strategy import load_strategy


def build(a):
    risk = Risk(a.max_daily_loss_bps, a.max_trades_per_day, a.stale_seconds, a.kill_file)
    gate = LLMGate(a.llm_url, a.llm_model, a.llm_timeout, a.llm_fail) if a.llm_url else None
    return Engine(load_strategy(a.strategy), risk, gate, a.log, a.notional, a.fee_bps, a.slip_bps)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("mode", choices=["replay", "live", "report"])
    p.add_argument("path", nargs="?")
    p.add_argument("--csv"); p.add_argument("--start"); p.add_argument("--end"); p.add_argument("--limit", type=int)
    p.add_argument("--strategy", default="flat")
    p.add_argument("--log", default="logs/run.jsonl")
    p.add_argument("--notional", type=float, default=1000.0)
    p.add_argument("--fee-bps", type=float, default=5.0, help="per side; 5 => 10 bps round trip")
    p.add_argument("--slip-bps", type=float, default=1.0, help="adverse slippage per fill")
    p.add_argument("--max-daily-loss-bps", type=float, default=100.0)
    p.add_argument("--max-trades-per-day", type=int, default=40)
    p.add_argument("--stale-seconds", type=int, default=300)
    p.add_argument("--kill-file", default="KILL")
    p.add_argument("--llm-url"); p.add_argument("--llm-model", default="local")
    p.add_argument("--llm-timeout", type=float, default=5.0); p.add_argument("--llm-fail", default="allow", choices=["allow", "veto"])
    p.add_argument("--state", default="logs/state.json")
    a = p.parse_args()
    if a.mode == "report":
        print(json.dumps(summarise(a.path or a.log), indent=1)); return
    eng = build(a)
    if a.mode == "replay":
        for bar in ReplayFeed(a.csv, a.start, a.end, a.limit):
            eng.on_bar(bar)
        print(json.dumps(summarise(a.log), indent=1)); return
    feed = LiveFeed()
    if os.path.exists(a.state):
        eng.restore(json.load(open(a.state)))
    warm = feed.fetch_closed(limit=500)
    eng.warm([b for b in warm if eng.last_ts is None or b.ts <= eng.last_ts])
    print("live paper run started; touch", a.kill_file, "to stop")
    while not eng.stopped:
        try:
            new = feed.fetch_closed(since_ms=(eng.last_ts + 60_000) if eng.last_ts else None, limit=1000)
        except ConnectionError as e:
            eng.log(event="feed_error", error=str(e)); new = []
        if eng.risk.killed() and eng.hist:
            eng.kill(eng.hist[-1])
            break
        for b in new:
            if eng.last_ts is None or b.ts > eng.last_ts:
                eng.on_bar(b)
        if eng.last_ts and time.time() * 1000 - eng.last_ts > a.stale_seconds * 1000:
            eng.on_stale(int(time.time() * 1000))
        json.dump(eng.snapshot(), open(a.state, "w"))
        time.sleep(5)


if __name__ == "__main__":
    main()
