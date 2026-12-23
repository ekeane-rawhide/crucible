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
