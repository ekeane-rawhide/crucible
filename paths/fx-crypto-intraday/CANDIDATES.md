# Candidate slate, round G1 (generated 2026-12-23). HYPOTHESES, NOT FINDINGS.

Incumbent for all: flat after costs, buy-and-hold, and random-entry control
matched on trade count and holding time. Gap to beat: net-of-cost edge that
survives out-of-sample halves. Prior-art screens are from memory, unverified.

| ID | Family | Short name | Prior-art risk | Independent data? | Rank |
|---|---|---|---|---|---|
| C0 | calibration | RSI oversold bounce (5m BTC) | known, expected dead | yes | run first |
| C1 | Transfer | First-hour -> last-hour momentum | high (Gao et al.) | yes | active |
| C6 | Mechanism | Vol-conditioned short reversal | high (Nagel) | yes | active |
| C2 | Mechanism | Funding-settlement window flow | medium | yes (funding history) | active |
| C3 | Boundary | Asian-range London-open breakout | high (retail folklore) | yes (needs FX data) | reserve |
| C4 | Negation | LLM regime gate adds nothing over a rule gate | medium | needs post-cutoff data | stage 2 |
| C5 | Boundary | Signal half-life vs LLM latency | low | yes (needs tick/1s data) | constraint check |
| C7 | Extension | Volatility-target sizing | known rediscovery | yes | relabelled |
| C8 | Boundary | Cross-venue / basis arbitrage | known, latency-bound | needs L2 data | dropped |

## C0: RSI oversold bounce (calibration corpse)
- Claim: long BTCUSDT 5m when RSI(14)<30, exit RSI>50 or 12 bars, has positive net expectancy.
- Prediction: net mean per trade <= 0 at 10 bps/side. Derivation: break-even gross edge is 20 bps round trip; I expect none.
- Kill: net mean <= 0, or loses to random-entry control.
- Status: slate. Purpose: confirms the adversary and harness can kill something.

## C1: Intraday momentum (first hour predicts last hour)
- Claim (crypto majors and FX majors, separately): sign of return over the first hour of the UTC trading day predicts the sign of the last hour's return.
- Mechanism: rebalancing and hedging flow late in the day follows early-day direction.
- Observable: realised hourly returns from public OHLCV; no model output used.
- Prediction: beta>0 and NW t>2 in each non-overlapping half; net mean per trade>0 with block-bootstrap CI excluding 0. Magnitude to be fixed in pre-registration before data is read (break-even gross edge = round-trip cost).
- Kill: any condition above fails, or random-entry control matches it.
- Strongest incumbent: random-entry control, buy-and-hold.
- Closest standard object: Gao, Han, Li, Zhou intraday momentum (unverified).
- Status: slate.

## C6: Volatility-conditioned short-horizon reversal
- Claim: 15-60 min reversal after large moves is profitable only in the top realised-volatility tercile, where liquidity providers are compensated.
- Observable: realised vol computed from lagged bars only; returns forward of signal time.
- Prediction: monotone profit gradient across vol terciles, top tercile net>0 at maker-only costs.
- Kill: no gradient, or top tercile net<=0 at 1x cost.
- Closest standard object: short-term reversal, Nagel liquidity provision (unverified).
- Status: slate.

## C2: Funding-settlement window
- Claim: on perpetual swaps, returns in a +-30 min window around 00/08/16 UTC settlement depend on the sign and size of the funding rate (extreme positive funding -> pre-settlement long unwinds).
- Observable: public funding-rate history plus price bars.
- Prediction: signed window return is monotone in funding bucket; effect > 2x round-trip cost.
- Kill: effect < 2x cost, or sign flips between halves.
- Closest standard object: funding-rate premium studies (unverified).
- Status: slate. Depends on funding history access (blocked this session).

## C3: Asian-range London-open breakout (FX)
- Claim: breaking the 00-07 UTC range at London open continues for 1-2h.
- Kill: net Sharpe<=0 at 1x cost, or indistinguishable from random entry at the same clock time.
- Closest standard object: session volatility periodicity; retail breakout folklore.
- Status: reserve. No FX data source identified yet.

## C4: LLM regime gate (the harness question)
- Claim: gating a base signal by an LLM's regime label (trending / ranging / event) improves net Sharpe over the ungated signal AND over a non-LLM rule gate (e.g. ADX or vol percentile).
- Observable: gate outputs on data AFTER the model's training cutoff, or on price series with dates and symbols obfuscated.
- Kill: no better than the rule gate, or no better than a shuffled-label gate, or the edge disappears on obfuscated data (contamination).
- Strongest incumbent: rule gate, then the ungated base.
- Status: stage 2. Meaningless until a base signal (C1/C2/C6) survives.

## C5: Latency boundary (constraint, not a profit claim)
- Claim: at the target horizon, the signal's decay half-life exceeds 10x the local LLM decision latency, so the harness does not bind.
- Kill: half-life < 10x measured latency.
- Status: constraint check, needs finer data.

## C7: Volatility-target sizing, relabelled "known rediscovery" (Moreira & Muir). Not tested as new.
## C8: Cross-venue / basis arbitrage, dropped: known, latency-bound, needs order-book data.

## Recommended order
1. C0 (corpse) through /falsify to calibrate the adversary.
2. Active slate of three: C1, C6, C2 (cap is three).
3. C4 only after one base signal survives. C5 alongside.
