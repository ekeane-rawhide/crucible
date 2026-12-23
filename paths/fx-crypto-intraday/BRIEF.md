# Brief: fx-crypto-intraday

- **Domain**: Intraday (hold < 24h) trading models on spot/perpetual crypto
  (BTC, ETH majors) and spot FX majors (EURUSD, GBPUSD, USDJPY).
- **Incumbent to beat**: (a) flat/cash after costs, (b) buy-and-hold of the same
  instrument over the same window, (c) a trivial rule matched on trade count and
  exposure (e.g. random-entry with identical holding times). Any claimed edge
  must beat (c) net of costs, not just (a).
- **Data available** (independent of any model?): Public OHLCV, funding-rate and
  (for FX) broker or vendor history. All independent of any hypothesis here.
  NOT YET CHECKED: access. The session network blocked data-api.binance.vision,
  data.binance.vision and api.kraken.com (HTTP 403); access requested separately.
  No FX source identified yet.
- **What a win means** (PROVISIONAL, user to confirm or change; nothing has been
  tuned to it): walk-forward out-of-sample, net of costs, >= 12 months, net
  annualised Sharpe >= 1.5, positive in >= 2/3 of calendar quarters, block-
  bootstrap 95% CI on mean per-trade net return excluding 0, and beating
  incumbent (c). "High returns" is deliberately defined by risk-adjusted,
  repeatable net return, not peak backtest P&L.
- **Cost assumptions** (to be replaced by the user's real venue/broker fees):
  crypto taker 10 bps/side, maker 2 bps/side (plus slippage stress at 2x);
  FX 1 bp/side spread plus 0.5 bp slippage. Every result is reported at 1x and 2x.
- **Constraints**: Automatable by a local LLM harness. Any LLM in the loop must
  be measured against the same pipeline with the LLM removed. Local inference
  latency (seconds) bounds usable signal half-life. Historical tests of an LLM
  are contaminated by its pretraining data; only post-cutoff or obfuscated
  series count.
- **Feasibility check**: PARTIAL. After the host allowlist change, a 2-row
  request to Binance public klines (BTCUSDT 5m) and a Kraken OHLC (XBTUSD 1h)
  both returned HTTP 200, so crypto bar data is reachable. NOT yet checked: history
  length (need >= 2 years for halves plus a walk-forward year), funding-rate
  history, any FX source, and tick/1s data for C5. No test has been run.
- **Prior to state plainly**: the literature I recall (from memory, not searched
  this session) says most published intraday anomalies shrink or vanish after
  costs and out of sample, so the default expectation for every candidate below
  is "does not survive".
