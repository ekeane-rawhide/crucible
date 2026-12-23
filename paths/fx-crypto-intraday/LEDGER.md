# Ledger (append only, never edit earlier entries)

## 2026-12-23 G1: generation round 1 (no runs yet)
Slate of 9 candidates written in CANDIDATES.md. No data has been loaded and no
test has been run. All specs below are predictions registered BEFORE any run.
Prior-art screening was from memory only (web search not used this session);
treat every "closest standard object" as unverified.

Pre-registered predictions and kill conditions (full cards in CANDIDATES.md):
- C0 (calibration corpse): RSI(14)<30 long on 5m BTCUSDT. Prediction: net mean
  per trade <= 0 at 1x taker costs. Kill: net CI excludes 0 on the positive side
  would be surprising and triggers a bug audit, not a celebration.
- C1 (intraday momentum): first-hour return predicts last-hour return with
  beta>0, Newey-West t>2 in BOTH non-overlapping halves, and net per-trade mean>0.
  Kill: either half t<2, or net CI includes 0, or loses to random-entry control.
- C2 (funding settlement window): signed return in +-30 min around 00/08/16 UTC
  depends on funding sign. Kill: effect < 2x round-trip cost, or sign unstable
  across halves.
- C3 (Asian-range London-open breakout, FX): Kill: net Sharpe<=0 at 1x cost, or
  not distinguishable from random-entry at London open.
- C4 (LLM regime gate): LLM gate improves net Sharpe over ungated base signal AND
  over a non-LLM rule gate, on post-cutoff data. Kill: not better than the rule
  gate, or no better than a shuffled-label gate.
- C5 (latency boundary): signal half-life at the chosen horizon > 10x local LLM
  decision latency. Kill: half-life < 10x latency.
- C6 (vol-conditioned reversal): short-horizon reversal profit rises with
  realized vol (liquidity-provision story). Kill: no monotone vol-bucket
  gradient, or net <= 0 at maker-only costs.
- C7 (vol-target sizing): known rediscovery of volatility-managed portfolios;
  included to be relabelled, not tested as new.
- C8 (cross-venue stablecoin/basis arb): known; not LLM-automatable at latency.

Sealed adversary predictions (not to be shown to the adversary):
- C1 -> Gao, Han, Li & Zhou (intraday momentum, equities/ETFs); crypto/FX
  analogues; will say effect decays after costs.
- C2 -> perpetual funding-rate literature and exchange-microstructure notes.
- C3 -> standard retail "Asian range breakout"; session volatility periodicity
  (Andersen & Bollerslev).
- C4 -> LLM-as-trader papers; adversary will find look-ahead contamination.
- C6 -> Nagel liquidity-provision reversal; Lehmann/Jegadeesh short-term reversal.
- C7 -> Moreira & Muir volatility-managed portfolios.

## 2026-12-23 D1: data pull (no hypothesis tested)
Source: data.binance.vision public monthly files, 2022-01 to 2026-11 (59 months).
Pulled: spot BTCUSDT and ETHUSDT 5m klines; USD-M futures BTCUSDT and ETHUSDT
fundingRate. Scripts: scripts/pull.sh, scripts/build.py. Checksums of the built
CSVs: DATA_MANIFEST.sha256. Raw data is gitignored (125 MB).
Checks run (verbatim results): 516,944 5m rows per symbol, 2022-01-01 00:00 to
2026-11-30 23:55 UTC; 0 duplicates; 16 missing bars per symbol; 0 rows with
inconsistent OHLC. Spot files switch from millisecond to microsecond timestamps
(201,312 microsecond rows; normalised to ms). Funding: 5,385 rows per symbol,
8h interval throughout. BTCUSDT close range 15,593.58 to 126,011.18; ETHUSDT
889.72 to 4,951.50.
Not obtained: any FX data (no source allowed or identified), tick/1s data for C5.
Not yet done: split definition. The two halves and the walk-forward year must be
fixed by date in a pre-registration BEFORE any signal is computed on this data.

## 2026-12-23 D2: tick data pull and FX attempt (no hypothesis tested)
Crypto ticks (for C5 only): spot BTCUSDT aggTrades from data.binance.vision
(already-allowed host), 2026-11-01 to 2026-11-30 (30 days), reduced on download
to 1-second bars (open/high/low/close, volume, signed volume, trade count) in
data/ticks/. Raw trade files deleted after reduction. One month only; C5
half-life estimates from it are a single regime and cannot support a general claim.
FX: host datafeed.dukascopy.com was added to the environment allowlist (user
approved). Two requests for one daily EURUSD 1-minute candle file failed with
"ws_closed_mid_exchange" (tunnel closed mid-exchange, not a policy denial). No FX
data obtained. C3 stays in reserve. Need a different FX source or a fix to the
connection before it can be tested.

## 2026-12-23 P1: pre-registration for C0, C1, C6, C2 (written BEFORE any signal is computed)
Scope: crypto only (FX deferred). Data: data/BTCUSDT_5m.csv, data/ETHUSDT_5m.csv,
data/*_funding.csv. Primary symbol BTCUSDT; ETHUSDT is the replication.
No parameter is fitted or swept: every rule below is a fixed zero-parameter spec
with textbook defaults, so the two halves are two independent tests of the same rule.
Splits (UTC, fixed now): Half A = 2022-01-01 to 2024-06-30. Half B = 2024-07-01 to 2026-11-30.
Execution: all signals use only information available at the decision bar's close;
entry at the NEXT 5m bar open, exit at a bar open. One position at a time, unit
notional, no leverage, no compounding. Net = gross - 20 bps round trip (taker,
10 bps/side). Stress: 40 bps. Maker-cost results (4 bps) are an UPPER BOUND only
(fills and adverse selection unmodelled) and never decide a verdict.
Verdict statistic: per-trade net return, 98.33% block-bootstrap CI (10-day blocks,
10,000 draws; alpha = 0.05/3 for three active candidates). Controls: (a) random-entry,
2,000 draws matched on trade count, hold duration and long/short ratio, strategy
gross mean must exceed the 98.33th control percentile; (b) unconditional long.
Rules:
- C0: RSI(14, Wilder) on 5m close < 30 and flat -> long. Exit at the first close with
  RSI > 50, or after 12 bars, whichever first.
- C1: each UTC day r_first = return from 00:00 open to 01:00 open. At 23:00 open go long if
  r_first > 0 else short; exit at 00:00 open. One trade per day. Also report the
  predictive regression r_last = a + b*r_first (Newey-West, 5 lags).
- C6: at each 5m close compute r_prev = return over the prior 12 bars and sigma =
  stdev of 5m log returns over the prior 288 bars. Signal when |r_prev| > 2*sigma*sqrt(12):
  trade AGAINST the move, hold 12 bars. Vol tercile = rank of sigma within the prior
  90 days of sigma values (top tercile above 66.7th percentile). Report by tercile.
- C2: at each settlement T in {00:00, 08:00, 16:00} UTC use the PREVIOUS settlement's rate
  (known at T-8h; the current rate is not known in advance and is NOT used). If it is in
  the top 20% of the prior 270 settlements: short at T-30min open, exit at T open. If in the
  bottom 20%: long likewise. Perp funding payments are not earned (spot price proxy).
Predictions with derivation (unit: bps per trade; sigma assumed 50 bps/hour from ~50%
annualised vol, to be checked and recorded against data afterwards):
- Break-even gross edge at taker cost = 20 bps. For a sign-of-yesterday-style rule
  edge ~ rho * sigma_hold * sqrt(2/pi). C1 needs rho ~ 0.50 at taker (rho ~ 0.10 at maker).
  C2's 30-minute window needs far more. I therefore predict C0, C1, C2 are KILLED at taker.
- C6 is the only one where conditioning on large moves raises per-trade variance enough to
  matter (2-sigma hourly move >= 100 bps; needs ~20% reversal). I predict the top vol
  tercile shows the highest gross mean but net <= 0 at taker. KILLED.
Overall expectation: nothing survives. A survivor would trigger a bug audit first.
Kill conditions (any one kills; the same rule applies to BTC and ETH):
- Net CI includes 0 or is below 0 in either half at 20 bps; or
- strategy gross mean does not exceed the 98.33th percentile of the random-entry control; or
- ETH replication has opposite-signed net mean in either half.
"Survived" additionally needs: net annualised Sharpe >= 1.5 (daily P&L, cash when flat) in
each half, and positive net P&L in >= 2/3 of calendar quarters (per BRIEF.md, provisional
criteria as stated; the user pulled data without changing them).
Unswept analyst choices acknowledged: UTC-midnight day boundary for C1 (arbitrary for a
24/7 market); the RSI, 2-sigma, 270-settlement and 20% thresholds are conventional, not
tuned. Results under any other choice are exploratory and cannot support a verdict.
