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
