# Paper-trading harness (paper only)

Runs a rule on live public 1-minute BTCUSDT bars, simulates fills with costs, logs every decision, and can run a local LLM
as a **veto-only** gate next to the plain rule so the LLM's contribution is measured, not assumed.
It has **no order-placement code and needs no API keys**. Adding real execution would be a separate, deliberate decision.

This harness is plumbing. It does not contain a profitable strategy. The only bundled rule (`h1`) was killed in `../LEDGER.md` (V3).

## Quickstart (stdlib only, Python 3.9+)
```bash
cd paths/fx-crypto-intraday/harness
python3 -m unittest tests.test_harness -v
python3 cli.py replay --csv ../data/BTCUSDT_1m.csv --start 2025-10-01 --end 2025-11-01 --strategy h1 --log logs/replay.jsonl
python3 cli.py live --strategy h1                        # live, public klines, paper fills
python3 cli.py live --strategy h1 --llm-url http://127.0.0.1:8080/v1 --llm-model local   # + local LLM veto gate
python3 cli.py report logs/run.jsonl
touch KILL                                               # flatten both paper accounts and stop
```
Any OpenAI-compatible local server works for `--llm-url` (llama.cpp `llama-server`, Ollama `/v1`, vLLM, LM Studio).

## How it is built
- `paper/feed.py` closed-bar feeds (live REST poll, CSV replay). A bar reaches the strategy only after it has closed.
- `paper/strategy.py` interface: `on_bar(closed_bars) -> -1|0|+1` for the next bar. Add yours as `--strategy pkg.module:Class`.
- `paper/broker.py` fixed-notional paper account. Orders set at a bar close fill at the next bar's open. Cost = fee per side (default 5 bps, so 10 bps round trip) + slippage per fill (CLI default 1 bp).
- `paper/risk.py` daily-loss halt, trades-per-day cap, stale-feed flatten, `KILL` file. Applied by the engine, never by the strategy.
- `paper/llm.py` veto-only gate. Cannot open, size or exit a trade. Every call is logged with latency; failure policy is `allow` or `veto`.
- `paper/engine.py` runs two accounts on the same signals: `base` (rules only) and `gated` (rules + LLM veto). Append-only JSONL log in `logs/`.
- `tests/` cost math, next-open fills, no look-ahead, kill switch, loss halt, veto-only, restart state, and that `h1` signals equal the backtest generator's (`scripts/p3_trades.py`).

## What would count as evidence
A log is not evidence. The path's rules (CLAUDE.md, LEDGER.md) apply: pre-register the rule and the bar first, use forward data only,
fix the number of trades in advance (a monthly mean with a few dozen trades cannot be told from luck; the smoke replay had SE 14.9 bps on 61 trades),
count every rule you try toward the multiple-comparison budget, and have a separate adversary attack the result before calling it anything.
To judge the LLM, compare `gated` against `base` on the same signals; an LLM that only helps on historical dates may be remembering them.

## Known limits (do not paper over these)
- Fills assume execution at the next bar's open plus slippage. No order book, queue position, partial fills, latency or maker rebates are modelled.
- One instrument, fixed notional, no compounding, no funding payments, no margin or liquidation model.
- Live feed uses Binance public spot klines via `data-api.binance.vision`. Check that host is allowed from wherever you run it.
- A 5-second polling loop sees a bar a few seconds after it closes; the paper fill still uses that bar's open, which flatters real-world latency.
- The `h1` example flips positions without a flat step when the sign repeats, so its trade count differs from the backtest's every-period round trip (signals are identical, tested).
