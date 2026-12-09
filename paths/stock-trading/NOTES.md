# Stock trading: domain traps for /falsify

Seed notes for this path. Kill checks specific to trading models:

- **Look-ahead bias**: any feature using information not available at
  decision time. Check timestamps, restated data, and index membership.
- **Survivorship bias**: a universe of today's tickers. Use point-in-time
  constituents including delisted names.
- **Multiple testing**: every strategy variant tried is a free parameter.
  Count them all; deflate significance accordingly. Hold out a final
  period untouched until the very end, once.
- **Costs and capacity**: spread, fees, slippage, borrow cost, market
  impact. A gross edge that vanishes after costs is killed(rigged).
- **Regime dependence**: report results by regime and by sub-period, not
  one pooled number.
- **Baselines that can win**: buy-and-hold, a volatility-matched constant
  exposure, and a simple momentum or mean-reversion rule. Include a
  trivial control matched on average exposure.
- **Self-generated data**: backtests on synthetic prices from the model's
  own assumptions validate only the algebra.
- **Prior-art screen**: most "new" signals reduce to factor premia
  (momentum, value, carry, low volatility) or known microstructure effects.
- **Reduction first**: ask whether the idea is a known factor rename.

Nothing here is investment advice.
