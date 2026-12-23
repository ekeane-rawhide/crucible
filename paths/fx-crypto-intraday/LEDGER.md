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

## 2026-12-23 R1: result of P1 (verbatim summary; full numbers in results/p1_results.json)
Code: scripts/run_p1.py run once as pre-registered, no parameters changed after seeing output.
Sweeps run: none. Trivial control: random-entry (2,000 draws) and unconditional long, in the table.
Units: bps per trade; net = gross - 20 bps taker round trip; CI is the 98.33% block bootstrap of net mean.

== BTCUSDT measured hourly return std bps 53.6
C0 A n 2170 gross 2.11 net -17.89 CI [-21.5,-14.5] ctrl_p98.33 2.69 beats_ctrl False uncondLong 2.11 sharpe -6.74 Q+ 0/10 
C0 B n 2305 gross 0.48 net -19.52 CI [-22.3,-16.7] ctrl_p98.33 2.90 beats_ctrl False uncondLong 0.48 sharpe -9.45 Q+ 0/10 
C1 A n 912 gross 0.03 net -19.97 CI [-24.6,-15.6] ctrl_p98.33 4.23 beats_ctrl False uncondLong -0.53 sharpe -7.21 Q+ 0/10 reg b -0.0334 NW_t -0.84
C1 B n 882 gross -0.55 net -20.55 CI [-23.8,-17.2] ctrl_p98.33 4.29 beats_ctrl False uncondLong -2.86 sharpe -9.95 Q+ 0/10 reg b -0.00544 NW_t -0.20
C6 A n 2613 gross -0.60 net -20.60 CI [-24.1,-17.2] ctrl_p98.33 2.32 beats_ctrl False uncondLong 0.98 sharpe -7.27 Q+ 0/10 
    vol tiers (n, gross bps): {'low': (926, -1.1), 'mid': (742, -1.3), 'top': (673, 2.6)}
C6 B n 2822 gross 0.04 net -19.96 CI [-23.2,-17.0] ctrl_p98.33 2.50 beats_ctrl False uncondLong 0.71 sharpe -9.08 Q+ 0/10 
    vol tiers (n, gross bps): {'low': (1118, -0.9), 'mid': (811, 0.1), 'top': (893, 1.2)}
C2 A n 707 gross 2.58 net -17.42 CI [-20.8,-13.9] ctrl_p98.33 3.69 beats_ctrl False uncondLong -0.12 sharpe -5.92 Q+ 0/10 
C2 B n 1096 gross 0.33 net -19.67 CI [-21.8,-17.4] ctrl_p98.33 2.76 beats_ctrl False uncondLong -0.47 sharpe -10.35 Q+ 0/10 
== ETHUSDT measured hourly return std bps 71.2
C0 A n 2324 gross -0.03 net -20.03 CI [-24.6,-15.8] ctrl_p98.33 3.36 beats_ctrl False uncondLong -0.03 sharpe -6.42 Q+ 0/10 
C0 B n 2332 gross -1.63 net -21.63 CI [-26.6,-16.8] ctrl_p98.33 3.42 beats_ctrl False uncondLong -1.63 sharpe -6.90 Q+ 0/10 
C1 A n 912 gross 0.35 net -19.65 CI [-25.2,-14.4] ctrl_p98.33 5.32 beats_ctrl False uncondLong -0.55 sharpe -5.52 Q+ 0/10 reg b -0.0332 NW_t -0.84
C1 B n 882 gross -0.37 net -20.37 CI [-24.7,-16.2] ctrl_p98.33 5.92 beats_ctrl False uncondLong -3.26 sharpe -7.33 Q+ 0/10 reg b -0.00585 NW_t -0.24
C6 A n 2665 gross -1.98 net -21.98 CI [-26.0,-18.2] ctrl_p98.33 3.31 beats_ctrl False uncondLong -0.65 sharpe -6.26 Q+ 0/10 
    vol tiers (n, gross bps): {'low': (932, -3.5), 'mid': (676, -0.3), 'top': (755, -0.6)}
C6 B n 2745 gross 1.17 net -18.83 CI [-23.2,-14.3] ctrl_p98.33 2.97 beats_ctrl False uncondLong 2.91 sharpe -6.21 Q+ 0/10 
    vol tiers (n, gross bps): {'low': (991, -5.1), 'mid': (867, 1.0), 'top': (887, 8.4)}
C2 A n 764 gross 0.07 net -19.93 CI [-23.6,-16.3] ctrl_p98.33 4.45 beats_ctrl False uncondLong -1.39 sharpe -5.70 Q+ 0/10 
C2 B n 1102 gross 1.97 net -18.03 CI [-21.4,-14.7] ctrl_p98.33 3.79 beats_ctrl False uncondLong 1.36 sharpe -7.14 Q+ 0/10 

As-run notes: 16 missing bars per symbol filled flat; C2 used strict inequalities against the 20/80 percentile (ties); measured BTC hourly std 53.6 bps vs 50 assumed.
Read of the numbers by me (NOT a verdict, no adversary has run): every net CI is entirely below zero; gross means are 0 to 2.6 bps (C6 ETH top vol tier 8.4 bps in half B) against a 20 bps cost; no half beat its random-entry control.

## 2026-12-23 V1: adversary verdict on P1/R1
Adversary: separate subagent, given only the P1 spec, run_p1.py, results and data (not the sealed predictions or candidate cards). Scripts it wrote are in the session scratchpad (adv_work/), not committed.
Adversary report (verbatim):
**Adversary report on P1 (C0, C1, C6, C2).** Scripts and outputs are in /tmp/claude-0/s/477840459867/scratchpad/adv_work/ (ind.py, ind2.py, plant.py, out30.json, out10.json). I read nothing under /home/user/crucible/paths except the data CSVs.

**Bottom line:** I found no bug that makes a live strategy look dead. The harness is not vacuous. The "nothing survives" conclusion holds at the stated 20 bps taker cost. It is nearly guaranteed by construction at that cost, and it says little about maker-cost or longer-horizon rules.

**(a) Findings, most severe first**

1. **The 20 bps taker cost makes the cost-based kill close to a foregone conclusion.**
   - Measured hourly std is 54 bps for BTC and 71 bps for ETH.
   - To clear 20 bps on a roughly 1h hold, gross must exceed 20 bps, about 0.37 sigma per trade. That needs a per-trade information coefficient of about 0.45, which is not credible for a zero-parameter rule.
   - The informative kill is therefore the cost-free one: gross versus the random-entry control. That test is genuine and fails in every cell. The "net CI below 0" criterion adds almost nothing on top of it.
   - 20 bps round trip is also twice the usual Binance USDT-perp taker cost (about 10 bps round trip). The spec ties a spot-price proxy to a spot-style fee.
2. **Maker-cost kills are not established.**
   - Control p98.33 is 2.3-5.9 bps, so the harness cannot resolve gross edges below about 3-5 bps.
   - A 4 bps maker cost is inside that blind zone. For example, BTC C2 half A has gross 2.58 bps against a 3.69 control threshold.
   - The spec says maker results never decide a verdict, so this does not break the stated verdict. It does mean "dead at any cost" cannot be claimed.
3. **The control is not matched to the half-sample.** `control()` draws entries from the entire 2022-2026 series for both halves. The drift mismatch is small (control means are 0.2-0.5 bps). The label "p98.33" is also wrong: the code takes `1-ALPHA/2`, which is the 99.17th percentile. That makes the beat-control test slightly stricter than labelled, and it cannot flip any verdict here.
4. **C2 does not test funding carry.**
   - It is a 30-minute drift test with no funding earned, so it says nothing about the real funding trade.
   - The "top 20%" cut is really about the top 5%: the 80th percentile sits on the 0.0001 floor, and the strict inequality means only rates above 0.0001 trigger a short (5.2% of BTC settlements).
   - Realized mix: half A has 67% longs and 230 shorts; half B has 58% longs and 455 shorts.
   - The 20/80 label overstates the signal's selectivity.
5. **The C6 vol-tercile rows are an uncorrected side analysis.**
   - ETH half B top tercile shows gross +8.4 bps (n=887). I estimate t of about 2.5 from assumed std and did not run it.
   - It is not replicated in BTC half B (1.2) or in either half A, which shows -0.6 for ETH and 2.6 for BTC.
   - After counting the 12 tier looks, it is not significant. Net is still about -11.6 bps at taker cost. It is a lead only, not a result.
6. **Minor issues.**
   - Half A includes the 2024-07-01 00:00 bar and half B includes Dec 1 entries, while the Sharpe days end on Nov 30.
   - 16 flat-filled bars per symbol are immaterial.
   - The RSI seed is not textbook Wilder (it starts from zeros, `min_periods=14`).
   - In C0 the "uncond_long" field equals the strategy gross by construction, because the strategy is long-only. The control mean is the real baseline.

**Check 1: power**
- I planted an edge into the real BTC and ETH series: in the 23:00-00:00 hour the price drifts by E bps in the direction of sign(r_first). The unmodified `run_p1.py` was copied and run on the planted data.
- +30 bps planted: gross recovered at 29.4-30.4 across all four BTC/ETH half cells; net +9.4 to +10.4; net CIs [5.2, 14.4], [6.0, 12.7], [4.7, 15.6], [5.3, 13.8] (BTC A, BTC B, ETH A, ETH B); beats control, net Sharpe 2.9 to 4.6, 9-10 of 10 quarters positive, regression NW t 4.3 to 7.8.
- +10 bps planted: gross detected and beats control (control p98.33 about 4.3-5.7); net -9.7 to -10.6, CI below 0, Sharpe negative, 0-1 of 10 quarters positive.
- The +10 bps case is correctly rejected at 20 bps cost, as it should be.
- The harness can say yes for a C1-type rule at gross of about 25 bps or more at taker cost. It can flag gross edges of about 5 bps or more against the control.
- I did not plant edges for C0, C2 or C6. Their mechanics share the same stats, control and bootstrap code, but I did not verify them.

**Check 2: look-ahead audit (code read; nothing found)**
- C0: RSI at close i leads to entry at open i+1. The exit check on r[j] at close j leads to exit at open j+1. The 12-bar cap exits at e+12. Indexing is correct.
- C1: the first-hour return is open 01:00 over open 00:00, and entry at 23:00 comes much later. No look-ahead.
- C6: sigma and r_prev use bars up to and including close i, and entry is at i+1. Tercile thresholds are `shift(1).rolling(25920).quantile`, so they use past data only. Tier labels "na" for the first 90 days are dropped from the tier table but kept in the totals.
- C2: every settlement time in the file falls on 00/08/16 UTC, and there are no duplicate timestamps. The window `rv[k-270:k]` contains `rv[k-1]`, the previous settlement, which was realized at T-8h. The current rate is excluded. Entry at T-30min is valid. The interval is 8h throughout.

**Check 3: independent recomputation (own code, no import of run_p1.py)**
- C1 BTC half A gross +0.025 vs JSON 0.03; half B -0.546 vs -0.55. C1 ETH half A 0.349 vs 0.35; half B -0.375 vs -0.37.
- C6 BTC half A gross (n=2613) -0.60 vs -0.60; half B (n=2822) 0.04 vs 0.04.
- C2 BTC half A gross (n=707) 2.58 vs 2.58; half B (n=1096) 0.33 vs 0.33.
- Trade counts match as well.
- The block bootstrap uses a circular 10-day block of trades with 98.33% quantiles, which is sound. The Sharpe and quarter logic is correct. The control's matched duration and long/short mix is a fair null for direction-agnostic edges.
- I did not independently recompute C0 or the NW regression. The planted run recovered the regression slope direction and t-stat, which is partial validation of that code.

**Check 4: unswept choices**
- Plausibly matter: the C1 timing (the first-hour to last-hour pairing and the UTC midnight boundary are arbitrary for a 24/7 market; the literature variant, Gao et al., uses the first and last 30 minutes of an equity session); the C2 cut and strict ties (see finding 4); the C6 hold and threshold (fixed 12 bars with a 2-sigma trigger is one point on a surface).
- Unlikely to matter: the 12-bar C0 cap and the 16 flat-filled bars.
- I did not run a sensitivity sweep, so none of this is quantified.
- Multiple comparisons: kills are "any condition fails", so more cells makes a kill easier. Survival needs every cell to pass, so the structure is conservative against false survivors, with no multiplicity inflation.

**Check 5: prior art. None of the four is new.**
- C0 is Wilder RSI oversold mean reversion (1978).
- C1 is market intraday momentum (Gao, Han, Li, Zhou, JFE 2018), with crypto replications.
- C6 is short-horizon reversal after large moves and overreaction (Lehmann 1990; De Bondt and Thaler).
- C2 is the contrarian use of funding extremes, which belongs to the perpetual-futures funding and basis literature (Ackerer, Hugonnier and Jermann; He, Manela, Ross and von Wachter). The cited carry trade is not what C2 tests.
- Any positive result would have been a rediscovery check first.

**(b) Verdicts**
- C0: Killed, because gross is 0.5-2.1 bps on BTC and does not beat control in any cell. The kill is trustworthy at taker cost.
- C1: Killed, because gross is about 0, the regression t is -0.84 and -0.20, and it is below control. The kill is trustworthy for this exact timing only. The wide control (4-6 bps) and the timing choice leave variants untested.
- C6: Killed, with the top-tercile and ETH-half-B lead flagged (finding 5). The kill is trustworthy for the 12-bar, 2-sigma rule.
- C2: Killed as a 30-minute pre-settlement drift rule. The carry strategy it is named after is unaudited.

**(c) What could be wrong with "nothing survives"**
- The 20 bps cost makes any 1h strategy fail almost regardless of the signal. Only the gross-versus-control result carries information.
- The tests cover a handful of rules at roughly 1h horizons on 5m bars. The conclusion does not cover rules with larger per-trade moves, a maker-fill execution model, or funding carry with payments.
- Sub-3 bps edges are invisible to the harness.

Verdicts recorded (adopting the adversary's, which I checked against R1 and have no reason to dispute):
C0: Killed (no gross edge over control; trustworthy at taker cost).
C1: Killed for the exact spec (first hour -> 23:00 hour, UTC day). Variants untested.
C6: Killed for the exact spec. ETH half B top vol tier (+8.4 bps gross) is a lead, uncorrected for 12 looks, not replicated on BTC.
C2: Killed as a 30-minute pre-settlement drift rule. Funding carry itself unaudited.
Survived: none. Known rediscovery: all four closest standard objects named above.
Corrections to my own earlier entries (added here, nothing above edited): (1) P1 said "top 20%" for C2, in effect the top ~5% of BTC settlements because of ties on the 0.0001 floor; (2) the label "98.33th percentile" in R1/run_p1.py is in fact the 99.17th (code uses 1-ALPHA/2); (3) the control draws from the full series, not the half; (4) 20 bps round trip is about 2x typical perp taker cost, so results at 10 bps would be less extreme but the gross-versus-control kill is unaffected.
Autopsy (what it taught, where it relocates): the informative test is gross versus control; at 5m-1h horizons gross edge is 0-3 bps and the harness cannot see below ~3-5 bps. A taker-cost strategy needs ~25 bps gross per trade (about 0.45 IC at 1h), so anything that works must either hold longer for bigger moves, trade rarely on a strong conditioning variable, or use maker execution. Relocations: C6 high-vol tier as a pre-registered replication, funding carry with payments earned, and longer-horizon rules, each with a maker-fill model.

## 2026-12-23 P2: pre-registration, round 2 on BTCUSDT 1-minute bars (written BEFORE any P2 signal is computed)
User direction: keep looping until something survives at >= 5% daily profit, then prove it.
Loop discipline I am imposing (and why): an open-ended search that stops only on a pass will
eventually pass by chance. So: (1) cumulative multiple-comparison budget: alpha = 0.05 / K where K
is the number of candidates ever tested in this path (P1: 4, P2: 3, so K = 7 and alpha = 0.00714
for P2; later rounds shrink it further); (2) a one-shot holdout and a one-shot forward set that no
development step may touch; (3) a cap of 3 rounds (P2, P3, P4) in this session. If the cap is hit
with no survivor, the report says "nothing survived" and nothing else.
Data: data/BTCUSDT_1m.csv (2021-12-01 to 2026-11-30, 2,629,360 rows, 80 missing bars filled flat).
Splits (UTC): Dev A 2022-01-01..2023-12-31. Dev B 2024-01-01..2025-12-31. Holdout H 2026-01-01..2026-11-30.
Forward F 2026-12-01..2026-12-22 (data/forward_sealed/, downloaded and checksummed, never opened).
H and F are run ONCE, only if a candidate passes Dev A and Dev B, and never used to adjust anything.
Costs: primary 10 bps round trip (perp-style taker). Stress 20. Maker 4 = upper bound, never decides.
Target definition: 5% daily at <= 3x leverage means unlevered mean daily net >= 167 bps on unit
notional. No liquidation or margin model yet; any survivor must get one in the proof stage.
Execution as in P1: signal at bar close, entry next 1m open, one position at a time, no compounding.
Candidates (zero tuned parameters; thresholds are conventional or chosen before seeing data):
- F1 (relocation of C6 to 1m): sigma = stdev of 1m log returns over prior 1440 bars; r15 = close[i]/close[i-15]-1;
  trigger |r15| > 3*sigma*sqrt(15) AND sigma above the 66.7th percentile of the trailing 90 days of sigma
  (computed from hourly-sampled sigma values, shifted 1, forward filled: implementation shortcut disclosed).
  Trade AGAINST the move, hold 15 bars.
- F2 (volume-shock continuation): volume[i] > 5 * median(volume[i-60..i-1]) AND |1m return| > 3*sigma.
  Trade WITH the bar direction, hold 5 bars.
- F3 (hour-of-day seasonality, walk-forward): each month refit on the trailing 730 days: mean return of each UTC hour
  (open of hour to open of next). Next month: long the top 3 hours, short the bottom 3, hold each hour as its own trade.
  Evaluated from 2024-01 only (Dev B, H, F); there is no Dev A for F3.
Survival at Dev stage, ALL of: unlevered mean daily net >= 167 bps in every evaluated dev half; 99.29%
block-bootstrap CI (10-day blocks of daily P&L) lower bound > 0; gross mean per trade above the 99.64th percentile of the
random-entry control (2,000 draws matched on count, hold, long/short mix, drawn within the same half); net daily Sharpe >= 1.5.
Then H and F must each show mean daily net >= 167 bps and positive.
Predictions with derivation: needed gross per trade = 10 bps cost + 167 bps / trades-per-day. At 10 trades/day that is 26.7 bps; at 100/day
it is 11.7 bps. P1 measured 0 to 3 bps of gross edge at 5m-1h. I predict F1, F2, F3 are all KILLED, with gross per trade
under 5 bps and daily net negative at 10 bps cost. A survivor would first trigger a bug audit.
Sealed adversary predictions: F1 -> short-horizon reversal / liquidity provision; F2 -> volume-shock momentum, news/liquidation
cascades (continuation fades by costs); F3 -> documented crypto time-of-day effects, unstable across regimes.
Unswept choices acknowledged: 3 sigma, 5x volume, 15/5-bar holds, top/bottom 3 hours, 730-day window.

## 2026-12-23 R2: result of P2, dev stage only (verbatim; full numbers in results/p2_dev.json)
Code: scripts/run_p2.py, run once, dev halves only. H (2026-01..11) and F (2026-12) were NOT evaluated for any strategy.
Units: bps; daily figures are mean daily net P&L on unit notional (bar to pass: 167). "need" = gross per trade needed to reach 167 bps/day at that trade rate.
F1 A n 763 tpd 1.05 gross 1.90 need 169.8 daily10 -8.5 daily20 -18.9 makerUB -2.2 CI [-17.8, 0.1] beats_ctrl False sharpe -1.78
F1 B n 1005 tpd 1.37 gross 6.29 need 131.5 daily10 -5.1 daily20 -18.8 makerUB 3.1 CI [-14.1, 2.8] beats_ctrl True sharpe -1.15
F2 A n 4496 tpd 6.16 gross 0.53 need 37.1 daily10 -58.4 daily20 -119.9 makerUB -21.4 CI [-68.6, -49.0] beats_ctrl False sharpe -11.75
F2 B n 4698 tpd 6.43 gross -0.97 need 36.0 daily10 -70.5 daily20 -134.8 makerUB -32.0 CI [-79.9, -60.8] beats_ctrl False sharpe -15.00
F3 A n 0 (by design: F3 is walk-forward from 2024-01, there is no Dev A)
F3 B n 4386 tpd 6.0 gross 2.17 need 37.8 daily10 -47.0 daily20 -107.0 makerUB -11.0 CI [-60.0, -34.6] beats_ctrl True sharpe -6.84
Sweeps run: none. Read of the numbers by me (NOT a verdict, adversary pending): no candidate comes within 170 bps/day of the 167 bps/day bar. F1 B (gross 6.3 bps, beats control) and F3 B (gross 2.2 bps) show small real-looking gross effects that cost removes.
Code wart disclosed: the printed key "control_gross_p99.64" is computed with an odd quantile expression and is not the 99.64th percentile; "beats_control" uses quantile(1 - ALPHA/2) = 99.64th. The adversary was asked to check this.
Disclosure (touches the holdout period, no strategy involved): after R2 I ran DESCRIPTIVE market statistics on BTC 1m data from 2022-01-01 through 2026-11-30 (including 2026), and on funding through 2026-11. Results, verbatim: 1,795 days; mean |close-to-close| daily move 1.80% (median 1.21%); mean high-low range 3.81%; days with |move| >= 5%: 116 (6.5%); perfect-hindsight daily direction at 1x earns 1.80%/day (about 2.8x leverage needed for 5%); capturing the entire high-low range at 1x earns 3.81%/day; funding per day mean 1.79 bps, max 22.01 bps. No strategy was evaluated on 2026 data, but anyone treating 2026 as untouched should know aggregate market statistics for it were computed.
Ceilings these imply (arithmetic, not a test): a +5%/day mean needs more than the perfect-hindsight daily-direction profit at 3x leverage, or near-perfect capture of the intraday range at 1.3x, every day, net of costs. Funding carry (mean 1.79 bps/day) cannot reach 500 bps/day at any leverage a venue allows.

## 2026-12-23 C1: correction to the R2 "ceilings" note, plus intraday ceiling (dev years only, 2022-2025, no strategy evaluated)
Correction: the R2 note compared a 5%/day target against perfect-hindsight DAILY direction (1.80%/day) and concluded leverage would be needed. The user clarified the goal is intraday trades, unlevered. That comparison understated what intraday trading could earn with perfect foresight, because intraday trades can catch several swings a day. Corrected figures below.
Perfect-foresight ceiling, trade every non-overlapping window, 1x, 1,460 dev days, mean |window move| (verbatim):
horizon 5m: 9.8 bps | gross 2834 bps/day | net of 10 bps every window -46 | only windows >10 bps: 1102 net bps/day
horizon 15m: 17.0 bps | gross 1631 | net 671 | only windows >10 bps: 921
horizon 60m: 34.0 bps | gross 815 | net 575 | only windows >10 bps: 610
horizon 240m: 69.1 bps | gross 414 | net 354 | only windows >10 bps: 359
Derived (arithmetic, assumes direction accuracy p is uniform across windows): net per window = (2p-1)*mean|move| - 10 bps. To reach 500 bps/day unlevered:
15m (96 windows/day): needs (2p-1) >= (500/96 + 10)/17.0 = 0.89, so p >= ~94.5%.
60m (24 windows/day): needs (2p-1) >= (500/24 + 10)/34.0 = 0.91, so p >= ~95.4%.
5m: impossible at 10 bps cost (mean move 9.8 bps is below the cost).
Measured so far: gross edges of 0 to 6 bps per trade, i.e. direction accuracy only slightly above 50%. So 5%/day unlevered intraday is not ruled out by arithmetic (perfect foresight clears it), but it needs ~95% directional accuracy at 15-60 minute horizons net of 10 bps costs.

## 2026-12-23 V2: adversary verdict on P2/R2
Adversary: separate subagent, given the P2 spec, run_p2.py, results and the 1m data truncated to before 2026-01-01 (told not to open forward_sealed/ or any 2026 bar). Its scripts are in the session scratchpad (adv_work2/), not committed.
Adversary report (verbatim):
**Verdict: the kills are trustworthy, but they are mostly uninformative. The 167 bps/day bar is unreachable for these trigger and hold designs even with perfect foresight. I found no look-ahead, and the machinery detects planted edges.**

**Ranked findings**

1. **The bar cannot be met (the biggest issue).** I assumed a perfect-direction oracle, which takes every triggered trade in its profitable direction. Its mean |return| per trade and daily net at 10 bps cost:
   - F1 A: oracle mean |ret| 54.8 bps per trade, oracle daily net 47 bps
   - F1 B: 50.2 bps, 55 bps
   - F2 A: 23.6 bps, 84 bps
   - F2 B: 19.7 bps, 62 bps
   - F3 B: 36.7 bps, 160 bps
   F3 needs 37.8 bps gross per trade, which exceeds its oracle mean of 36.7. So the P2 spec could not have produced a survivor, and "Killed at >=167" is true by construction. It says nothing about whether a small gross edge exists.
2. **Power check passed.** I planted a synthetic edge on each strategy's exit price and ran the unmodified `evaluate`:
   - F2 +40 bps: 188 and 187 bps/day, passes_167 true, CI lower bound 167 and 170, beats control, Sharpe 23.
   - F1 +170 bps: 169 and 229 bps/day, pass.
   - F3 +40 bps: 211 bps/day, pass.
   - F2 +20 bps and F1 +60 bps: correctly fail the 167 bar but show CI > 0.
   - Planting 0 reproduces the original numbers.
3. **No look-ahead found.**
   - Truncation-invariance test: I cut the data at 2024-06-30 and recomputed. F1, F2 and F3 trade lists before the cut are identical (996, 5752 and 1068 trades).
   - F1 threshold: `thr[i]` uses hourly sigma samples only through bar 60(h-1), which is before the start of bar i's hour. Brute-force quantiles at 4 indices match exactly, and the threshold is up to 2 hours stale, which is conservative.
   - F1 sigma includes bar i, which is legitimate because the signal is taken at bar close.
   - F2 median: `shift(1)` gives the window i-60..i-1, which is correct.
   - F3: training uses `t < month start` and entry is at the hour open. Conservative detail: consecutive same-direction hours are charged 10 bps each, and merging them would cut cost only slightly.
4. **Independent F2 recompute matches exactly.** I used my own numpy code with np.median over sliding windows and my own gap fill. Half A gave n=4496 and gross 0.5255 bps. Half B gave n=4698 and -0.9734 bps. I also verified the rolling std by hand and found 0 duplicate timestamps and 80 gaps.
5. **Control is a weak null and the key is mislabelled.**
   - `control_gross_p99.64` is actually `quantile(1 - ALPHA/4)`, which is the 99.82nd percentile. `beats_control` uses 1 - ALPHA/2, the 99.64th.
   - Evidence: F3 B has gross 2.17 against a printed "p99.64" of 2.22, yet `beats_control` is true.
   - The control draws random entries anywhere in the half with matched hold and sign mix, but it does not match volatility regime or hour of day. F1 trades only in high-vol regimes, so its own trade-level SE is 2.33 bps, while the control's spread is about 0.9 bps.
   - Using F1's own SE, F1 B has t = 2.7 (p ~ 0.007, borderline against alpha 0.0071), and F1 A has t = 0.66. "Beats control" for F1 B is overstated. It is still far below cost. F3 B has t = 2.6.
6. **F3 half A is empty by design, not a bug.** The loop starts at 2024-01 and the spec says so. The data begins 2021-12-01, so a full 730-day window exists only from 2023-12. Still, the survival rule says "every evaluated dev half". An empty A means F3 can never formally pass, which is a spec gap. It does not change the kill.
7. **Daily P&L, Sharpe and CI logic is sound.** The circular 10-day block bootstrap gives a two-sided 99.29% interval. P&L is assigned by exit date and reindexed to all days. Sharpe uses sqrt(365). The power test confirms it. Minor: costs are 10 bps flat with no slippage or funding, and the 5-bar entry is next open.

**Per-candidate verdicts**
- F1: Killed. It is a known rediscovery of short-horizon reversal and liquidity provision. Half B shows 6.3 bps gross, and that is not robust, since half A shows 1.9. Excluding the top 5 trades takes B to 4.4. It earns only about 8 bps/day gross against a 167 bps/day bar. The kill is trustworthy.
- F2: Killed. It is a known rediscovery of volume-shock momentum. Gross is about 0 (+0.5 in A, -1.0 in B, t = -2.1 in B). The kill is trustworthy.
- F3: Killed. It is a known rediscovery of hour-of-day seasonality. Gross is 2.2 bps (t = 2.6), and the net loss is large. It was never tested across regimes, because half A is empty. The kill is trustworthy.
- Survived: none.

**Prior art (cited from memory, not checked):** Nagel 2012 "Evaporating Liquidity" and Avellaneda-Lee for F1. Gervais-Kaniel-Mingelgrin 2001 (the high-volume return premium) for F2. Eross-Urquhart-Wolfe 2019 and Baur et al. on Bitcoin intraday seasonality, plus the Heston-Korajczyk-Sadka 2010 intraday patterns, for F3.

**Anything wrong with the conclusion:** "Nothing survived" is correct. But the report should state that 167 bps/day was infeasible by oracle bound, so P2 tested the bar rather than the existence of edge. Next rounds should either lower the bar or use triggers with a larger oracle ceiling. Fix the mislabelled key and add a vol-matched control.

Verdicts recorded: F1 Killed (known rediscovery). F2 Killed (known rediscovery). F3 Killed (known rediscovery; never tested across regimes, spec gap). Survived: none.
My own flaw, stated plainly: I did not compute oracle ceilings for F1-F3 before pre-registering the 167 bps/day bar. By the adversary's calculation the bar could not have been met by any of them even with perfect direction (F3 oracle 160 < 167). P2 therefore tested the bar, not the existence of an edge. Corrections: (1) key "control_gross_p99.64" is the 99.82nd percentile; beats_control uses the 99.64th; (2) F1 B "beats control" is overstated: against its own trade-level SE it is t = 2.7, borderline at alpha 0.0071; (3) the control does not match volatility regime or hour of day.
Autopsy / relocation: kills at 167 bps/day say nothing about whether any gross edge exists. Any further round must (a) compute the oracle ceiling before fixing the bar, (b) use a vol-matched, hour-matched control, (c) state separately what net edge per trade exists and what bar it would clear, so the verdict is not decided by an infeasible threshold.

## 2026-12-23 P3: pre-registration, round 3, LOWERED BAR (written BEFORE any P3 outcome is computed)
User direction: "lower bar" (no number given). I chose the bar below BEFORE testing, from feasibility, and not from any result.
New bar: unlevered mean daily net >= 10 bps (about 0.1%/day) at 10 bps round-trip cost, intraday holds only, no leverage.
Retroactive effect on P2 (arithmetic on logged R2 numbers): F1 B daily -5.1, F2 -58/-70, F3 -47: all fail the new bar too. P1 rules were all net-negative at 20 bps. Nothing from P1/P2 passes.
Oracle ceilings computed first (dev years only, descriptive, no direction predicted), per trigger (mean |return| per trade, trades/day, oracle daily net at 10 bps):
H1 A 70.1 bps, 6.00/day, 361 | H1 B 68.5, 6.00, 351 | H4 A 102.0, 1.52, 140 | H4 B 88.0, 1.83, 143 | H7 A 108.9, 1.00, 99 | H7 B 108.8, 1.00, 99.
All ceilings are >= 9.9x the bar, so the bar is feasible. Gross per trade needed for 10 bps/day: H1 11.7, H4 15.5-16.6, H7 20.0.
Implied direction accuracy needed (uniform-accuracy assumption): H1 about 54%, H4 about 58-59%, H7 about 59%.
Multiplicity: K = 7 (P1, P2) + 3 = 10 candidates, alpha = 0.05/10 = 0.005 for all P3 intervals and control percentiles.
Splits unchanged: Dev A 2022-01-01..2023-12-31, Dev B 2024-01-01..2025-12-31, one-shot Holdout H 2026-01-01..2026-11-30, one-shot Forward F 2026-12-01..22 (sealed). H and F are not evaluated by run_p3.py.
Candidates (zero tuned parameters; trade generators in scripts/p3_trades.py, written before any outcome):
- H1 4h time-series momentum: at 00/04/08/12/16/20 UTC trade the sign of the prior 240-bar return, hold 240 bars.
- H4 24h breakout: when a 1m close exceeds the highest high (or falls below the lowest low) of the prior 1440 bars, trade with the break, next open, hold 240 bars, one position at a time.
- H7 US-session momentum: sign of the 14:00->14:30 UTC return; trade 14:30 open to 20:00 open. Fixed UTC clock; US daylight saving shifts the real open by an hour, disclosed and not corrected.
Survival at Dev stage, ALL of: mean daily net >= 10 bps in BOTH halves; 99.5% block-bootstrap CI (10-day blocks of daily P&L) lower bound > 0 in both; gross mean per trade above the 99.75th percentile of BOTH controls (control 1: random entry times within the half, matched hold and long/short mix; control 2: SAME entry times with permuted signs, which matches hour-of-day and regime); net daily Sharpe >= 1.5 in both halves. Then H and F each: mean daily net >= 10 bps.
Per-trade results also reported two-sided: a significantly NEGATIVE gross would be a reversal lead only, to be pre-registered as a new candidate and counted in K, never claimed.
Predictions with derivation: P1/P2 measured gross edges of 0 to 6 bps at 5m-1h horizons, i.e. accuracy near 50-51%. H1 needs 54%, H4 and H7 need 58-59%. I predict all three are KILLED (gross per trade under 6 bps, daily net below zero). Longer holds raise oracle ceilings but not accuracy. A survivor triggers a bug audit first.
Sealed adversary predictions: H1 -> time-series momentum (Moskowitz-Ooi-Pedersen) at intraday horizons, weak after costs; H4 -> Donchian/turtle breakout; H7 -> Gao-Han-Li-Zhou intraday momentum, shaky out of its equity setting.
Known weak points acknowledged in advance: (a) control 2 is a strong null by design; (b) 10 bps flat cost, no slippage; (c) one parameter set per rule, no sweeps.

## 2026-12-23 R3: result of P3, dev stage only (verbatim; full numbers in results/p3_dev.json)
Code: scripts/p3_trades.py + scripts/run_p3.py, run once. H and F NOT evaluated. alpha = 0.005.
Units: bps. gross = per trade; daily = mean daily net on unit notional (bar: 10). need = gross per trade needed for 10 bps/day.

H1 A n 4380 tpd 6.0 gross 1.34 (t 0.79) hit 0.455 need 11.7 | daily10 -51.9 daily20 -111.8 makerUB -15.9 CI [-79.5,-23.3] | beat c1 False c2 False | sharpe -3.58 | pass False
H1 B n 4384 tpd 6.0 gross -2.25 (t -1.45) hit 0.468 need 11.7 | daily10 -73.4 daily20 -133.4 makerUB -37.5 CI [-97.1,-48.4] | beat c1 False c2 False | sharpe -5.83 | pass False
H4 A n 1107 tpd 1.52 gross -4.97 (t -1.11) hit 0.389 need 16.6 | daily10 -22.7 daily20 -37.9 makerUB -13.6 CI [-41.7,-3.1] | beat c1 False c2 False | sharpe -2.48 | pass False
H4 B n 1339 tpd 1.83 gross -5.21 (t -1.51) hit 0.432 need 15.5 | daily10 -27.8 daily20 -46.1 makerUB -16.8 CI [-42.5,-12.5] | beat c1 False c2 False | sharpe -3.24 | pass False
H7 A n 730 tpd 1.0 gross 11.33 (t 1.85) hit 0.495 need 20.0 | daily10 1.3 daily20 -8.7 makerUB 7.3 CI [-15.6,19.3] | beat c1 False c2 False | sharpe 0.15 | pass False
H7 B n 731 tpd 1.0 gross 2.42 (t 0.41) hit 0.506 need 20.0 | daily10 -7.6 daily20 -17.6 makerUB -1.6 CI [-23.2,6.9] | beat c1 False c2 False | sharpe -0.90 | pass False

Sweeps run: none. Read of the numbers by me (NOT a verdict, adversary pending): no candidate passes the 10 bps/day bar in either half. H1 and H4 are net-negative in both halves. H4 gross is negative in both halves (-5.0 and -5.2 bps, t -1.1 and -1.5): breakout continuation loses, which would be a reversal LEAD only and is not claimed. H7 A gross 11.3 bps (t 1.85) is not repeated in B (2.4, t 0.41). Maker-cost figures are upper bounds only.

## 2026-12-23 V3: adversary verdict on P3/R3
Adversary: separate subagent; given P3 spec, p3_trades.py, run_p3.py, results and 1m data truncated to before 2026-01-01 (told not to read the ledger, forward_sealed/, or any 2026 bar).
Adversary report (verbatim):
**Verdicts: H1, H4 and H7 are all Killed at the pre-registered bar, and I found nothing that makes the kills untrustworthy.** I used only the allowed files. The data was truncated to bars before 2026-01-01 (last bar 2025-12-31 23:59), and nothing under crucible/paths was touched.

**Findings, ranked (none changes the conclusion):**
1. **Reproduction.** Re-running run_p3 on the truncated data reproduces the claimed numbers.
   - H1 A: n 4380, gross 1.34 bps.
   - H1 B: n 4383 against the claimed 4384. The last Dec-2025 trade exits into the sealed period, which I removed.
   - Daily net: H4 -22.7 and -27.8 bps; H7 +1.3 and -7.6 bps.
   - H7-A "beats control" is False.
2. **Power.** I added a planted edge to each trade's gross and to the control-2 returns. The harness detects it.
   - +25 bps: the bar is passed for all three rules in both halves. Both controls are beaten and the CI lower bounds are above 0, except H4-A, whose CI is [-3.8, 34.6]. H4 Sharpe is 1.65 and 2.09.
   - +20 bps (near the bar for H1): H1 passes easily, with daily net 68 and 47 bps. H7 passes the bar, but H7-B has Sharpe 1.48 and a CI that includes 0, which fails the full survival rule. H4 fails the bar, with daily net 7.6 and 8.8 bps.
   - The harness is neither vacuous nor over-strict. Its `passes_bar_10bps` flag covers the 10 bps bar only. Survival also needs the CI, controls and Sharpe, which are checked separately.
3. **Look-ahead.** I found none.
   - H1: the signal uses c[i-1] against c[i-240], and entry is at the open of bar i. The signal is fully known before entry.
   - H4: the rolling max and min are shifted by one bar. The close of bar i triggers, and entry is at the open of bar i+1.
   - H7: the signal uses o[i+30]/o[i] and entry is at o[i+30]. That is the same price, so the signal and fill coincide, but nothing from the future is used. It is slightly generous, not a leak.
   - Truncation: cutting at 2024-06-30 left trades identical for H1 (5655), H4 (1480) and H7 (943).
4. **Independent H1 half A.** I rebuilt it from the raw CSV with plain loops over 4-hourly timestamps. It gives n 4380 and mean gross 1.3370 bps, which matches the harness exactly.
5. **Controls and statistics.**
   - Control 1 draws entry times in-half with matched durations and permuted signs. That is a fair, weak null.
   - Control 2 keeps the same trades and permutes signs, so it is a fair, stronger null.
   - `beats_control` is computed at q = 1 - alpha/2 = 99.75% as stated.
   - Daily P&L sums trade bps by exit day with zero-filled days. That is consistent, and exposure never exceeds 1x.
   - Bootstrap: the circular 10-day blocks are fine. Sharpe: sqrt(365) scaling is fine.
   - Minor caveats: control 2 is one-sided, so negative gross is judged only by the t-stat. The data has one gap (2023-03-24, 81 min, 80 flat-filled bars), which is immaterial. H4 trades cluster, so its t-stats are somewhat overstated, which makes the negative gross even less significant.
6. **H4 negative gross and H7-A +11.3 bps are plausibly noise.**
   - H4: gross is -5.0 and -5.2 bps, with t = -1.1 and -1.5. Pooled t is about -1.9, which is not significant even before multiplicity. A reversal would earn about +5 bps gross, well under the 10 bps cost. No follow-up is warranted.
   - H7: gross is 11.3 bps (t 1.85) in A and 2.4 bps (t 0.41) in B. Pooled t is about 1.6. With K=10 it fails to beat either control. Not worth following up.
7. **Prior art.**
   - H1: Moskowitz-Ooi-Pedersen time-series momentum, plus intraday crypto momentum/reversal work such as Wen et al. 2022.
   - H4: Donchian/turtle channel breakout, tested by Brock-Lakonishok-LeBaron. This is a known rediscovery.
   - H7: Gao-Han-Li-Zhou intraday momentum, though they trade the last half-hour in equities, not a 5.5h hold. Also related to Zarattini opening-range-breakout work.

Verdict per candidate: H1 Killed (known rediscovery), trustworthy. H4 Killed (known rediscovery), trustworthy. H7 Killed (known rediscovery), trustworthy.
Each kill holds for these zero-parameter rules at flat 10 bps cost, one parameter set each. The data does not support claiming that BTC has no edge generally.
Minor hygiene point: run_p3 loads the full file, so sealed bars can enter the exit price of the last Dec-2025 trade. The effect is negligible.

Verdicts recorded: H1, H4, H7 Killed (known rediscovery). Survived: none. Holdout H and forward F still unused.
Status of the whole path: 10 candidates tested across 3 rounds (C0, C1, C6, C2, F1, F2, F3, H1, H4, H7), 0 survivors, at 20 bps cost (P1), 10 bps cost with a 167 bps/day bar (P2, bar infeasible by oracle), and 10 bps cost with a 10 bps/day bar (P3, feasible). Autopsy: at 5m-4h horizons on BTC 1m/5m bars with flat taker costs, simple zero-parameter rules show gross edges of -5 to +11 bps per trade with no repeatable sign across halves. Remaining unexplored (not claimed dead): maker execution (needs order-book data not available here), funding carry with payments (ceiling about 1.8 bps/day), FX (no data obtained), cross-asset or order-flow signals.

## 2026-12-23 S1: feasibility screen for round 4 (new data: taker flow, open interest, top-trader positioning). NO strategy outcome computed, nothing registered, nothing tested.
User direction: "keep going until you succeed". Cap on rounds lifted. The pre-registration, sealed holdout/forward set and multiplicity correction stay, because they are what make a pass mean anything.
New data pulled: 1,826 daily Binance USD-M futures metrics files (2021-12-01..2026-11-30: open interest, top-trader long/short ratio, taker long/short volume ratio); taker-buy volume added from the existing 1m klines (data/BTCUSDT_1m_flow.csv). Metrics are made available 5 minutes after create_time. Missing: OI 0.03% of minutes, top-trader ratio 16.38% of minutes.
Candidate triggers written as signal generators only (scripts/p4_trades.py): J1 hourly taker-flow imbalance extreme (|z|>2 vs trailing 30d), trade with it, hold 60 bars. J2 open-interest flush (z<-2) with a >2 sigma 1h price move, fade the move, hold 240 bars. J3 top-trader long/short ratio extreme (|z|>2) at 4h boundaries, fade the crowd, hold 240 bars.
Oracle ceilings on dev years only (perfect direction, mean |return| per trade; verbatim):
J1 A n 790 tpd 1.08 oracle mean|ret| 29.8 oracle daily net@10 21.5 | gross/trade needed for 10bps/day 19.2
J1 B n 867 tpd 1.19 oracle mean|ret| 26.7 oracle daily net@10 19.8 | gross/trade needed for 10bps/day 18.4
J2 A n 195 tpd 0.27 oracle mean|ret| 112.1 oracle daily net@10 27.3 | gross/trade needed for 10bps/day 47.4
J2 B n 104 tpd 0.14 oracle mean|ret| 98.2 oracle daily net@10 12.5 | gross/trade needed for 10bps/day 80.3
J3 A n 197 tpd 0.27 oracle mean|ret| 56.2 oracle daily net@10 12.5 | gross/trade needed for 10bps/day 47.1
J3 B n 344 tpd 0.47 oracle mean|ret| 85.0 oracle daily net@10 35.3 | gross/trade needed for 10bps/day 31.2
Implied direction accuracy needed for 10 bps/day (uniform-accuracy approximation, (2p-1)*mean|ret| = needed gross): J1 about 82%; J2 about 74% (A) and 91% (B); J3 about 92% (A) and 68% (B).
Screen decision (rule I applied to myself after P2's mistake): do not register a test whose perfect-foresight ceiling is under about 3x the bar or that needs more than about 60% accuracy. All three fail the screen. They are NOT tested and NOT counted in K, so no claim is made about them; the finding is only that triggers this rare cannot clear even a 10 bps/day bar at 10 bps cost unless they are right far more often than any result in this path suggests.
Lesson: daily net = trades/day x (edge - cost). With a 10 bps round-trip cost, rare triggers cannot reach even 10 bps/day, and frequent triggers (P1-P3) show edges of -5 to +11 bps per trade with no repeatable sign. The lever that would change this is cost (maker execution) or a genuinely informative new feature, not more rules on price, volume, OI or positioning at these horizons.

## 2026-12-23 P5: pre-registration, FX round (EURUSD, GBPUSD, USDJPY), written BEFORE any P5 outcome is computed
User direction: test forex at standard average fees, no leverage (account under 2k, so returns are on notional = returns on capital).
Data: FXCM public weekly 1-minute archive (bid and ask), host candledata.fxcorporate.com (Dukascopy connections were closed by the egress tunnel, not usable). Bars converted to mid. Timestamps are UTC (weekend gap and Sunday/Friday hours checked). Dev data 2021-01-03..2025-12-31 (about 1.79M rows per pair). 2026 weeks 1-17 and 32-50 are in data/fx/sealed and NOT used by this round; the Dec 2026 forward window is part of them.
Data facts (verbatim): median FXCM bid-ask spread EURUSD 0.20 pips (mean 0.32), GBPUSD 0.50 (0.76), USDJPY 0.40 (0.57). The archive's spreads are tighter than a typical retail account, so the PRIMARY cost is the standard retail average, not the archive spread.
Costs (round trip, in pips, converted to bps at the entry price): primary EURUSD 1.0, GBPUSD 1.5, USDJPY 1.0 (about 0.9, 1.2, 0.7 bps). Stress 2x. Optimistic sensitivity: observed archive spread. Intraday holds only, no swap/rollover, no leverage.
Oracle ceilings computed first on dev years (perfect direction, mean |return| over the hold; verbatim examples): EURUSD X1 A 17.5 bps (oracle net per trade 16.6, 0.95 trades/day), B 13.4 (12.5); EURUSD X2 A 18.5, B 13.8; EURUSD X3 A 20.1, B 15.5; GBPUSD X1 20.8 / 14.8, X2 22.1 / 14.8, X3 23.7 / 16.7; USDJPY X1 15.2 / 16.4, X2 17.3 / 17.7, X3 18.5 / 18.7. About one trade per pair per business day, held about 5 hours.
So even with perfect foresight an equal-weight 3-pair portfolio of these rules earns about 13-19 bps per day unlevered (0.13-0.19%/day). Applying my own screen from S1 (ceiling at least 3x the bar, accuracy needed at most about 60%): at 60% accuracy gross per trade is about 0.2 x 16 = 3.2 bps, about 2.1 bps/day net, so the bar is set at 2 bps/day.
BAR: equal-weight portfolio mean daily net >= 2.0 bps (about 0.02%/day, about 5% per year simple, unlevered) in BOTH dev halves. Splits: Dev A 2021-01-01..2023-06-30, Dev B 2023-07-01..2025-12-31. One-shot Holdout H = 2026 weeks 1-17, one-shot Forward F = 2026 weeks 32-50; neither is evaluated by this round's script.
Multiplicity: K = 10 (crypto) + 3 = 13, alpha = 0.05/13 = 0.00385.
Candidates (zero tuned parameters; generators in scripts/fx_trades.py, fixed UTC clock, London daylight saving shifts the real open by an hour: disclosed, not corrected):
- X1 Asian-range breakout: range = high/low 00:00-07:00 UTC; after 07:00 the first 1m close beyond the range sets the side; enter next open; exit 12:00 UTC open. At most one trade per day.
- X2 London-open momentum: sign of the 07:00->07:30 open-to-open return; trade 07:30 open -> 12:00 open.
- X3 Asia-session reversal: fade the sign of the 00:00->07:00 return; trade 07:00 open -> 12:00 open.
Each is run on all three pairs; the verdict is on the equal-weight portfolio (each pair gets 1/3 of capital; no trade means idle capital), with per-pair numbers reported.
Survival at Dev stage, ALL of: portfolio mean daily net >= 2.0 bps in both halves; 99.8% block-bootstrap CI (10-day blocks of daily P&L) lower bound > 0 in both; pooled gross per trade above the 99.81th percentile of BOTH controls (control 1: random entry times with matched durations and permuted signs; control 2: same entries with signs permuted within pair); net daily Sharpe >= 1.5 in both. Then H and F must each show mean daily net >= 2.0 bps.
Predictions with derivation: 5-hour moves have a standard deviation of roughly 20 bps, and to clear the bar the rules need about 58-60% accuracy; no cheap session rule is known to reach that on majors after costs, so I predict X1-X3 are KILLED, with gross per trade within a few tenths of a bp of zero and net around -1 bp per trade. A survivor triggers a bug audit first.
Sealed adversary predictions: X1 -> retail session-breakout folklore; X2 -> Gao-Han-Li-Zhou intraday momentum transferred to FX; X3 -> session reversal / overnight-drift documented effects that are weak after costs.
Known weak points acknowledged in advance: fixed UTC session times; flat cost model; mid prices (no bid/ask fill logic); majors only.

## 2026-12-23 R5: result of P5, dev stage only (verbatim; full numbers in results/p5_dev.json)
Code: scripts/fx_trades.py + scripts/run_fx.py, run once. Holdout H and forward F NOT loaded. alpha = 0.00385.
Units: bps. gross/net per trade pooled over three pairs; daily = equal-weight portfolio mean daily net (bar: 2.0); 2x cost and observed-spread (optimistic) shown as sensitivities.

X1 A n 1753 gross 0.07 (t 0.11) hit 0.485 net/trade -0.90 | daily -0.81 (2x cost -1.68, obs spread -0.20) CI [-2.7,0.9] | beat c1 False c2 False | sharpe -0.76 | pass False
    per pair gross: {'EURUSD': (617, 0.34), 'GBPUSD': (625, -0.97), 'USDJPY': (511, 1.01)}
X1 B n 1572 gross -0.01 (t -0.02) hit 0.505 net/trade -0.95 | daily -0.76 (2x cost -1.51, obs spread -0.23) CI [-2.0,0.5] | beat c1 False c2 False | sharpe -0.95 | pass False
    per pair gross: {'EURUSD': (559, -0.64), 'GBPUSD': (565, -0.6), 'USDJPY': (448, 1.51)}
X2 A n 1942 gross -0.46 (t -0.74) hit 0.507 net/trade -1.43 | daily -1.42 (2x cost -2.38, obs spread -0.75) CI [-3.8,0.8] | beat c1 False c2 False | sharpe -1.20 | pass False
    per pair gross: {'EURUSD': (647, 0.34), 'GBPUSD': (647, -0.43), 'USDJPY': (648, -1.3)}
X2 B n 1807 gross 0.08 (t 0.16) hit 0.517 net/trade -0.83 | daily -0.77 (2x cost -1.61, obs spread -0.18) CI [-2.4,0.7] | beat c1 False c2 False | sharpe -0.89 | pass False
    per pair gross: {'EURUSD': (602, 0.09), 'GBPUSD': (602, 0.36), 'USDJPY': (603, -0.21)}
X3 A n 1944 gross -0.29 (t -0.44) hit 0.501 net/trade -1.25 | daily -1.25 (2x cost -2.21, obs spread -0.59) CI [-3.2,0.7] | beat c1 False c2 False | sharpe -1.03 | pass False
    per pair gross: {'EURUSD': (649, -0.69), 'GBPUSD': (648, 0.39), 'USDJPY': (647, -0.57)}
X3 B n 1809 gross -0.33 (t -0.61) hit 0.502 net/trade -1.24 | daily -1.15 (2x cost -1.99, obs spread -0.57) CI [-2.9,0.6] | beat c1 False c2 False | sharpe -1.20 | pass False
    per pair gross: {'EURUSD': (604, 0.89), 'GBPUSD': (602, -0.11), 'USDJPY': (603, -1.77)}

Sweeps run: none. Read of the numbers by me (NOT a verdict, adversary pending): pooled gross is within +-0.5 bps of zero in every cell (t between -0.74 and +0.16), hit rates about 50%; no rule beats either control; every portfolio daily mean is negative at the standard cost, and still negative at the optimistic archive spread. Individual pair cells (e.g. USDJPY X1 gross +1.0/+1.5 bps) are not repeated across rules or halves and are not claimed.

## 2026-12-23 V5: adversary verdict on P5/R5
Adversary: separate subagent, given the P5 spec, fx_trades.py, run_fx.py, results and the FX mid files truncated to before 2026-01-01 (told not to read the ledger or data/fx/sealed/).
Adversary report (verbatim):
**Verdict: the kill is trustworthy for these exact fixed-clock rules, and I found no bug that changes it. It only rules out gross edges above about 3.5 bps/trade.** I ran everything on data truncated at 2025-12-31.

**Ranked findings**
1. **Power (check 1).** Rerunning run_fx.py unchanged reproduces p5_dev.json exactly: gross t runs -0.74..+0.16, and the 0-edge run is identical to base.
   - I wrapped fx.trades to add +e bps to the exit price in the signalled direction. +4 bps gives a pass in both halves: X1 daily net 2.78/2.45, CI lower bounds 0.9/1.2, Sharpe 2.6/3.1, both controls beaten. X3 passes too, at 2.73/2.55.
   - +3 bps fails: daily net 1.6-1.9, the CI lower bound touches 0 or goes slightly below, and X3 Sharpe is 1.4-1.7. +2.5 fails clearly.
   - So the smallest planted edge that passes is about 3.5 bps/trade (realised gross about 3.7-4.0, hit rate about 57-60%). The binding test is the 2 bps/day net bar, not the CI or the controls.
   - So "dead" means "no gross edge above about 3.5 bps". Edges of 1-2 bps gross (pooled 95% CI is about +-1.3) are not excluded. They also could not pay 1 pip anyway.
2. **Guard bug in fx_trades.py (check 2), immaterial.** `_at` returns -1 for a missing 00:00 bar, and the guard `min(i7,i12)<0` never tests i0. On 2-3 days per pair (e.g. 2023-12-26, 2024-01-02, 2025-12-26) i0=-1, and `go[i0]` then reads the day's LAST bar. That is look-ahead for X3 on those days; X1 and X2 are unaffected. It affects 2-3 of about 650 trades per pair per half, so it cannot move the means.
3. **Everything else in timing is clean.**
   - Signals use only data up to the entry open (X1 uses the closed bar and enters the next open; X2 and X3 are open-to-open).
   - Sunday bars are skipped, Friday ends at 22:00, and holidays drop out.
   - Trades are indexed by position but stamped with timestamps. The only gap exposure is a missing minute after an X1 break, which delays entry by a minute.
   - Truncation invariance holds: cutting at 2023-06-30 gives identical trades for all 9 pair/rule combinations.
4. **Independent X3 EURUSD half A (check 3).** My own timestamp-based code gives n=649 and mean gross -0.687 bps (t -0.65), matching the harness (649; -0.69).
5. **Controls (check 4).** Both are sign-permutation nulls, so they have mean 0 by construction and add little beyond the gross t-test.
   - Control 1 draws random entry times with matched row counts. Its null is narrower than the rule's own trades (p99.81 of 1.6 vs about 1.85 for control 2) because it includes quiet hours and no vol-matching, so it is slightly lenient. Control 2 is the proper one.
   - The 99.81th percentile arithmetic is right: 1-alpha/2 = 0.99808. But with 2000 draws it rests on about the 4 largest values, roughly +-8% noisy.
   - The bootstrap "99.8% CI" is really a 99.6% interval, because it takes alpha/2 in each tail with alpha already 0.0038. This is cosmetic.
6. **Daily series (check 5).** Per-trade net divided by 3, summed by exit day, reindexed over business days with 0 for idle days, and Sharpe at sqrt(252) are all correct. The planted run exercised them.
7. **London DST (check 6).** With fixed 07:00 UTC, the winter hours (about 5 months) are measured an hour before the real 08:00 open. I rebuilt all three rules on a DST-correct London 08:00 clock with exit at open+5h (EURUSD/GBPUSD/USDJPY pooled, 2021-2025). They are still about 0:
   - X1 -0.01 bps (t -0.02). X2 -0.23 (t -0.58). X3 -0.43 (t -0.98).
   - Summer/winter splits are all |t|<1.4. DST does not rescue anything.
8. **Prior art (check 7), recalled from memory and not verified.**
   - X1: retail "London/Asian-range breakout" folklore, with FX intraday seasonality (Breedon & Ranaldo 2013, Ito & Hashimoto).
   - X2: Gao-Han-Li-Zhou 2018 intraday momentum, an equity result applied to FX.
   - X3: time-of-day reversal and order-flow patterns (Ranaldo 2009, Breedon & Ranaldo 2013).

**Per candidate**
- X1: Killed, trustworthy. X2: Killed, trustworthy. X3: Killed, trustworthy.
- None is a "Known rediscovery" in the sense of surviving. All three are known folklore with no edge here.
- No candidate is "Survived" or "Unaudited". The 2026 holdout/forward data is not needed, since all three fail dev.

**Caveats on the conclusion**
- A kill here covers only the specific untuned clock rules on 3 majors with mid prices. It says nothing about other sessions, instruments, bid/ask-aware execution or event-driven rules.
- Costs are not what kills these. Gross is about 0, so even the observed-spread cost (-0.2 to -0.75 bps/day) fails.

Verdicts recorded: X1, X2, X3 Killed (known folklore; no edge). Survived: none. FX holdout H and forward F were never loaded.
My correction: the adversary found a guard bug in fx_trades.py (missing 00:00 bar let X3 read the day's last bar on 2-3 days per pair). I fixed the guard (now min(i0, i7, i12) < 0) and reran as scripts/run_fx.py on the fixed code; the fixed-code summary is in results/p5_summary_fixed.txt (verbatim output below the original R5 numbers in the repo). The original R5 numbers above stand as run; the fixed rerun is a check, not a replacement.
Also noted: the "99.8% CI" label is really 99.6% (alpha/2 per tail with alpha = 0.0038); the power analysis shows the harness only passes a planted edge of about 3.5 bps gross per trade or more, so these kills rule out edges above that, not smaller ones.
Autopsy: on majors, fixed-clock session rules held ~5h show gross edge indistinguishable from zero (pooled CI about +-1.3 bps), and unlevered the ceiling is about 0.15%/day even with perfect foresight. Nothing in FX at this scale and leverage can produce high intraday returns; a 1-2 bps gross edge, if it existed, could not pay a 1 pip cost.

## 2026-12-23 P6: pre-registration, cross-sectional market-neutral rules (crypto and FX), written BEFORE any P6 outcome is computed
User direction: "keep testing for a good, reliable edge on either markets". Everything before this was single-asset. These rank many assets against each other and hold a market-neutral long/short basket (gross exposure 1, 0.5 long and 0.5 short, no leverage beyond that), so the market's direction does not matter.
Data: crypto = Binance spot 1h klines for 50 USDT pairs chosen from memory of 2021-era large caps (it includes coins that later collapsed, e.g. LUNA, FTT, but it cannot include coins I did not think of: residual survivorship bias, disclosed). FX = the FXCM 1m mid files for EURUSD, GBPUSD, USDJPY, AUDUSD, NZDUSD, USDCAD, USDCHF, converted to 7 currencies vs USD. 2026 files (crypto and FX) are in data/*/sealed and are NOT loaded by this round.
Integrity check before registering (descriptive, outcome-blind): max hourly |return| across 50 symbols is LUNA 283% and SAND 100%; 16 hours over 50% in total, nearly all LUNA's real May 2022 collapse. No rename discontinuities. No symbol excluded.
Oracle ceilings computed first (perfect ranking, 4 long / 4 short for crypto, 2 / 2 for FX; verbatim):
Y1 crypto reversal 4h lookback / 4h hold: A 5272 periods, oracle gross 182 bps/period (1093 bps/day), B 140 (842/day).
Y2 crypto momentum 24h lookback / 8h hold: A 2637 periods, oracle gross 257 bps/period (770/day), B 199 (598/day).
Y3 FX momentum (00:00->07:00 return vs USD, hold 07:00->12:00): A 628 days, oracle gross 19.9 bps/day, cost 1.43 bps/day; B 15.6, cost 1.50.
Costs: crypto 6 bps per side per unit of turnover (5 bps fee + 1 spread; perps assumed for shorts; funding ignored, disclosed), stress 12. FX: round-trip pips per pair (EURUSD 1.0, GBPUSD 1.5, USDJPY 1.0, AUDUSD 1.2, NZDUSD 1.5, USDCAD 1.5, USDCHF 1.5) on each leg's weight, fully re-traded daily; stress 2x.
BARS (set from feasibility, screen from S1: capture of the oracle at most about 20%): crypto xs mean daily net >= 10 bps (needs about 7.5-10% of the oracle gross per period at 100% turnover); FX xs mean daily net >= 2 bps (needs about 17% of the oracle). Both unlevered beyond the market-neutral basket.
Splits: crypto Dev A 2021-02-01..2023-06-30 (first month is volume warm-up), Dev B 2023-07-01..2025-12-31. FX Dev A 2021-01-01..2023-06-30, Dev B 2023-07-01..2025-12-31. One-shot Holdout H (2026 weeks 1-17 / 2026-01..04 for crypto) and Forward F (FX 2026 weeks 32-50; crypto 2026-08..11) are not evaluated by this round's script.
Multiplicity: K = 13 + 3 = 16, alpha = 0.05/16 = 0.003125.
Candidates (zero tuned parameters; generators in scripts/xs_rules.py):
- Y1 crypto cross-sectional reversal: every 4h (00,04,..,20 UTC) take the top 20 coins by trailing 720h quote volume (known through t-1, with >= 600 valid hours); rank by return from open[t-4h] to close[t-1h]; LONG the 4 worst, SHORT the 4 best, weights 0.125 each; hold 4h to open[t+4h] (missing exit price: ffilled up to 24h, else flat).
- Y2 crypto cross-sectional momentum: every 8h (00, 08, 16 UTC), same universe; rank by 24h return; LONG 4 best, SHORT 4 worst; hold 8h.
- Y3 FX cross-sectional momentum: each business day rank the 7 currencies by 00:00->07:00 UTC return vs USD; LONG the 2 strongest, SHORT the 2 weakest, weights 0.25 each; hold 07:00 open -> 12:00 open. Fixed UTC clock (London DST shift disclosed; the P5 DST check showed it did not matter for single-pair rules).
Survival at Dev stage, ALL of: mean daily net >= bar in BOTH halves; block-bootstrap CI (10-day blocks of daily P&L) at alpha = 0.003125 has lower bound > 0 in both; pooled gross per period above the (1 - alpha/2) percentile of a random-rank control (2,000 draws: random k long / k short among the same eligible coins each period); net daily Sharpe >= 1.5 in both halves (sqrt(365) crypto, sqrt(252) FX); for crypto, ALSO the mean daily net bar must hold with 2022-05-01..2022-06-30 (LUNA collapse) excluded. Then H and F must each meet the bar.
Predictions with derivation: crypto xs at 100% turnover pays 12 bps per period of cost; reversal/momentum at these horizons would need a rank information coefficient of roughly 0.07-0.10 (capture 7.5-10% of the oracle) to clear 10 bps/day. Published cross-sectional crypto effects are at weekly horizons and weak intraday; the market-neutral structure removes beta but not costs. I predict Y1, Y2 are KILLED at the stated cost (gross per period near or below 12 bps, with the LUNA window carrying a disproportionate share if any gross exists). FX: the P5 single-pair tests showed zero gross; ranking across currencies could in principle differ but I predict Y3 KILLED. A survivor triggers a bug audit first, and its dependence on the collapse window is checked.
Sealed adversary predictions: Y1 -> cross-sectional short-term reversal / liquidity provision in crypto (Nagel; crypto-specific reversal papers), costs dominate; Y2 -> cross-sectional crypto momentum (Liu-Tsyvinski-Wu), weekly not intraday; Y3 -> currency momentum (Menkhoff et al.) at much longer horizons, none intraday.
Known weak points acknowledged in advance: survivorship in the coin list; perps funding ignored; equal weights; top-20 by own-venue volume; fixed UTC clock; no market-impact model for 4 coins per side (small size assumed, order sizes are retail).

## 2026-12-23 R6: result of P6, dev stage only (verbatim; full numbers in results/p6_dev.json)
Code: scripts/xs_rules.py + scripts/run_xs.py. 2026 files not loaded. alpha = 0.003125.
Bug disclosure: my FIRST run had a timezone bug in the daily aggregation (a tz-aware vs naive index mismatch), so every daily figure printed 0.00 and every "pass False" was meaningless. Per-period numbers were correct and are identical in the rerun. I fixed ONLY the aggregation line and reran; the buggy output is kept in results/p6_summary_BUGGY_daily_zero.txt. No rule, bar or parameter was changed. I did see the per-period gross numbers (including Y2) before fixing the bug; the pass/fail bars were fixed in P6 beforehand.
Units: bps. Period = one rebalance; daily = mean daily net of the market-neutral basket (bars: crypto 10, FX 2).

Y1 A periods 5272 gross/period 3.08 (t 1.99) cost 9.41 net -6.33 | daily -37.94 (2x cost -94.32) CI [-60.3,-16.0] | beats_null True | sharpe -2.98 | pass False | excl LUNA: -39.55
    by year: {'2021': -48.3, '2022': -31.3, '2023': -32.3}
Y1 B periods 5485 gross/period 0.05 (t 0.05) cost 9.27 net -9.22 | daily -55.28 (2x cost -110.83) CI [-72.8,-39.7] | beats_null False | sharpe -6.78 | pass False 
    by year: {'2023': -58.9, '2024': -43.1, '2025': -65.6}
Y2 A periods 2637 gross/period 8.02 (t 2.96) cost 5.57 net 2.45 | daily 7.33 (2x cost -9.37) CI [-18.7,41.0] | beats_null True | sharpe 0.51 | pass False | excl LUNA: 2.01
    by year: {'2021': 19.0, '2022': 8.0, '2023': -15.6}
Y2 B periods 2743 gross/period 4.66 (t 2.58) cost 5.47 net -0.81 | daily -2.43 (2x cost -18.84) CI [-19.3,16.2] | beats_null True | sharpe -0.26 | pass False 
    by year: {'2023': 13.4, '2024': -11.4, '2025': -1.4}
Y3 A periods 648 gross/period -0.54 (t -1.03) cost 1.43 net -1.97 | daily -1.96 (2x cost -3.38) CI [-3.6,-0.6] | beats_null False | sharpe -2.34 | pass False 
    by year: {'2021': -2.0, '2022': -2.2, '2023': -1.4}
Y3 B periods 602 gross/period -0.12 (t -0.27) cost 1.50 net -1.61 | daily -1.49 (2x cost -2.87) CI [-2.8,-0.1] | beats_null False | sharpe -2.28 | pass False 
    by year: {'2023': -1.4, '2024': -1.3, '2025': -1.7}

Sweeps run: none. Read of the numbers by me (NOT a verdict, adversary pending): all six cells fail the pre-registered bar. Y1 (4h reversal) and Y3 (FX momentum) are clearly negative. Y2 (crypto 24h momentum, 8h hold) is the only interesting row: gross per period is positive in BOTH halves (+8.0 bps t 2.96; +4.7 bps t 2.58) and beats the random-rank null in both, but net is +7.3 bps/day (CI -18.7..+41) then -2.4 bps/day, below the 10 bps bar, Sharpe 0.51 and -0.26, and its 2021-2022 profit shrinks to +2.0 bps/day with the LUNA window excluded. A gross effect of this size is a lead only: it is within the cost of the rebalance (about 5.5 bps per period) and the Dev B year pattern is 13.4 / -11.4 / -1.4.

## 2026-12-23 V6: adversary verdict on P6/R6
Adversary: separate subagent; given the P6 spec, xs_rules.py, run_xs.py, results, dev-only crypto panels and FX files truncated to before 2026-01-01 (told not to read the ledger or any sealed folder).
Adversary report (verbatim):
**Adversary report P6 (crypto/FX cross-sectional). Dev data only (crypto to 2025-12-31; FX truncated before 2026).**

**Bottom line:** I found no bug that makes a real effect look dead. The kills hold. Y2's gross effect is probably real but small, and part of it is non-tradable tail events. It sits below any plausible cost.

**Ranked findings**
1. **Machinery has power.**
   - Y2: I planted +X bps per period (long basket +X, short basket -X) and ran the real `evaluate`. Gross rose by exactly X. Y2 passes every criterion in both halves (bar, bootstrap CI, Sharpe >=1.5, null, LUNA-excluded) at X about 6.5. That is total gross about 14.5 bps per period in A and about 11.2 in B. At X=6 it narrowly fails (CI lower bounds -0.4 and -1.9).
   - FX: with the same plant, Y3 passes at X about 4 (gross about 3.5-3.9 bps per day). Nothing in cost, daily series, CI, null or Sharpe blocks a real edge.
2. **Look-ahead: none found.**
   - Volume ranking uses shift(1). Signal is close[i-1] against open[i-lookback]; entry at open[i].
   - Truncation test: Y2 weights are identical when data are cut at 2022-12-31 and at 2023-07-02. Scrambling all data after 2022-03-01 leaves earlier weights unchanged.
   - FX signal ends at the 07:00 open, which is also the entry price. This is an idealisation, not look-ahead.
   - Small defect: the panel has 14 missing hours (e.g. 2021-08-13 02-05), so positional offsets i-24 and i+8 are off by up to 4 hours around those gaps. Negligible.
3. **Independent recompute of Y2 A (my own code):** 2637 periods, gross +8.018 bps, t 2.96. This matches theirs exactly. Half B matches to 0.002 bps (4.663 against 4.661); the largest single-period difference is 5 bps, from tie or order handling.
4. **Cost model is correct for continuous 8h rebalancing.**
   - Cost is 6 bps x sum|dw| against the previous basket. Y2 comes to 5.57 bps per period in A and 5.47 in B, versus a ceiling of 12.
   - Cosmetic bug: in `evaluate`, the line `prev = p["w"] if (...hold_h...) else {}` is immediately overwritten by `prev = p["w"]`, and `hold_h` is a leaked global. The only gap (one in A) changes nothing: cost is 5.572 either way.
   - Not modelled: weight drift, final liquidation, perp funding and market impact. None would reverse a kill.
5. **Y2 lead (exploratory, not verdicts).**
   - Fragile to the collapse coins: LUNA alone contributes +2.6 of the 8.0 bps per period in A. Excluding LUNA, FTT and UST gives A gross 5.3 (t 2.1) and B 4.3 (t 2.4). LUNA's price goes to 0.0000 (2022-05-13), then there is an 18-day gap, then the relaunched token at about $9.85. Shorting it in the collapse was not realistically capturable.
   - Outliers: median per-period gross is 1.7 bps in A and -0.1 in B. The 10%-trimmed mean is 3.0 and 1.6. Dropping the top 3 contributing coins leaves 3.0 bps in A and 1.4 in B.
   - Unstable over time: gross by year is 11.8 (2021), 8.3 (2022), 0.5 (2023 H1), 9.7 (2023 H2), 1.7 (2024), 5.1 (2025).
   - Universe size: top-10 gives A 10.7 / B 5.9; top-30 gives A 8.0 / B 3.6. Gross shrinks as the universe widens.
   - Serial correlation: lag-1 autocorrelation is 0.13 in A and 0.06 in B. Newey-West t is 2.43 in both halves, against raw 2.96 and 2.58. The raw t is mildly inflated; at 2.4 it is still well below the 3.0 that the pre-registered alpha=0.003125 implies. The 2.4 includes LUNA.
   - Hindsight/survivorship: I expect it to be conservative for momentum. Survivors that bounced hurt the short leg, and dead coins that would have paid shorts are absent. I did not test this.
6. **Null fairness.** The random-rank null uses the same eligible coins and the same returns, and has mean zero. Its 99.84th percentile is about 5 bps in A and 3.9 in B. The test is fair. Y2 beats it, but only the pooled mean is tested, and LUNA sits inside that pool.
7. **Prior art.** Y2 is a known cross-sectional momentum family (Liu-Tsyvinski-Wu). It is documented at weekly horizons; the intraday evidence is thin. Y1 is known short-term reversal. Y3 is currency momentum at much longer horizons.

**Verdicts**
- Y1: Killed. Gross is +3.1 bps in A and 0.05 in B, against about 9.3 bps of cost per period. Not close.
- Y2: Killed at the pre-registered bar. Gross is positive in both halves, but net is +7.3 then -2.4 bps per day, and at 2x cost it is -9.4 and -18.8. Its gross is a known-family rediscovery (weak, intraday-compressed), not a survivor.
- Y3: Killed. Gross is -0.5 and -0.1 bps with t of about -1, against a 1.4-1.5 bps cost. There is no gross edge to rescue.

**Trustworthy?** Yes. The kills are trustworthy: no look-ahead, correct costs, a power check passed, and my recompute matches.

**Y2 assessment:** the gross effect is likely real but weak, about 3-5 bps per period outside the collapse and tail events. That is not tradable at 5.5 bps of cost, and the evidence is concentrated in a few coins and periods. A caveat on "real": the data cannot separate it from a hindsight-chosen universe, and the 50 coins were picked from memory. A clean test would need a point-in-time universe, which this data cannot supply.

Verdicts recorded: Y1, Y2, Y3 Killed. Survived: none. Holdout H and forward F (crypto and FX) never loaded.
Why I am NOT registering a Y2 follow-up (decision, not an omission): Y2's gross outside the collapse coins is about 3-5 bps per period (adversary), and the best plausible turnover cut would bring cost to roughly 3 bps, so a follow-up could net roughly 1-2 bps per period (about 3-6 bps/day) on a hindsight-chosen universe. The 10 bps/day bar was fixed before the results; lowering it to fit a lead I have already seen would be shopping for a bar, and a clean test needs a point-in-time universe this data cannot supply. The lead is recorded here for anyone who can supply that data or a cheaper execution cost.
Path status: 16 candidates tested (C0, C1, C6, C2, F1, F2, F3, H1, H4, H7, X1, X2, X3, Y1, Y2, Y3), 0 survivors, every adversary found the kills trustworthy. One lead: crypto 24h cross-sectional momentum, gross about 3-5 bps per period outside tail events, below cost.
Autopsy: market-neutral cross-sectional structure raises the oracle ceiling by two orders of magnitude but not the captured edge; captured gross stays within a few bps per rebalance, the same order as costs.

## 2026-12-23 P7: pre-registration, point-in-time perpetual-futures cross-sectional momentum (Y2P), written BEFORE any P7 outcome is computed
User direction: "keep going with a point-in-time universe". This replaces the P6 weakness the adversary named (a 50-coin universe chosen from memory with hindsight).
Data: Binance public archive, USD-M USDT perpetuals, 1h klines and funding-rate histories, 2021-01..2025-12. The symbol list is the archive's own listing (935 perp prefixes; 637 have files in the window, 15,176 of 15,177 price files and 14,912 of 14,913 funding files obtained), so every perp that existed at a date, including later-delisted ones, is in the data. Symbols with data at: 2021-02-01 86, 2023-01-01 154, 2025-06-01 465 (verbatim from the builder). No 2026 data was pulled for this round. Instrument is the perpetual, so shorting is possible by construction (point-in-time shortability) and real funding is charged.
Rule (identical to Y2 except universe, instrument, funding): every 8h (00, 08, 16 UTC) the eligible set uses only data through t-1: >= 600 valid hourly closes in the trailing 720h, >= 500 valid hourly returns, trailing-720h std of hourly log return >= 20 bps (drops stablecoin/fiat-like pairs), then the 20 largest by trailing-720h quote volume. Rank by return from open[t-24h] to close[t-1h]. LONG the 4 highest, SHORT the 4 lowest, weights 0.125 each (gross exposure 1, market neutral). Enter at open[t], exit at open[t+8h] (missing exit price: last valid price carried forward, no limit). Funding: the rate settled at t+8h is charged on the position held through settlement: pnl = -sum(w x rate) (longs pay when the rate is positive).
Costs: 6 bps per side on turnover (5 bps taker fee + 1 bp spread), stress 12 bps. Informational only (never decides): 3 bps per side.
Splits: A 2021-02-01..2023-06-30, B 2023-07-01..2025-12-31 (January 2021 is warm-up). One-shot holdout (2026) and forward (late 2026) exist in the archive but have NOT been downloaded; they are loaded only if a candidate passes both dev halves.
BAR (unchanged from P6, fixed before any P7 number exists): mean daily net >= 10 bps in both halves, unlevered beyond the market-neutral basket.
Multiplicity: K = 16 + 1 = 17, alpha = 0.05/17 = 0.00294.
Survival at Dev stage, ALL of, in BOTH halves: mean daily net >= 10 bps; block-bootstrap CI (10-day blocks) at alpha has lower bound > 0; net daily Sharpe >= 1.5; gross per period above the (1 - alpha/2) percentile of the random-rank null (2,000 draws, same eligible coins and returns); Newey-West (3 lags) t of gross per period >= 2.97 (the two-sided z for alpha); mean daily net still >= 10 bps with 2022-05-01..2022-06-30 (LUNA collapse) excluded; mean daily net still > 0 after removing the P&L of the 3 coins that contributed most. Then H and F must meet the bar (loaded once).
Predictions with derivation: the P6 adversary measured Y2 gross of about 5.3 (A) and 4.3 (B) bps per period outside collapse coins and top-10 as larger; the PIT universe is wider and a perp universe has fewer micro caps early, so I expect gross of 3-6 bps per period. Cost at 6 bps/side with about 45% turnover is about 5.5 bps per period; funding on a long-winners/short-losers book is likely a net drag of about 0-2 bps per period (winners attract positive funding). Net per period therefore about -3 to +1 bps, about -10 to +3 bps/day, below the 10 bps/day bar. I predict KILLED. At 3 bps/side it could be slightly positive (about +1 to +4 bps/day), still below the bar. A survivor triggers a bug audit first.
Sealed adversary predictions: cross-sectional momentum, weak intraday; point-in-time universe lowers gross vs the hand-picked universe; funding eats part of the edge; tail events (a few coins) drive the pooled mean.
Known weak points acknowledged in advance: 6 bps per side may be high or low for illiquid late-listed coins (a wider spread would hurt more); no market impact or borrow constraints beyond perp availability; hourly bars hide intra-hour dynamics; entry at hour open with the signal ending one hour earlier (conservative gap of 1h in the signal, matching P6); exit prices carried forward when a perp stops trading.

## 2026-12-23 R7: result of P7, dev stage only (verbatim; full numbers in results/p7_dev.json)
Code: scripts/build_pit.py, scripts/pit_rules.py, scripts/run_pit.py. No 2026 data was downloaded. alpha = 0.00294.
Bug disclosure (two, both mine, neither changes a rule, bar or parameter): (1) my first run returned 0 periods because the panel timestamps were saved in microseconds and the loader read them as nanoseconds (every row landed in January 1970). The only change: unit="us" in pit_rules.load. The empty output is kept in results/p7_summary_BUGGY_idx_1970.txt. No outcome had been computed at that point. (2) none other found by me; the adversary is asked to look.
Units: bps. gross/funding/cost/net per 8h period; daily = mean daily net of the market-neutral basket (bar: 10). INFO_cost3 is informational only.

A primary_cost6 periods 2638 gross 4.69 (NW t 1.47) fund 0.00 cost 5.52 net -0.82 | daily -2.47 CI [-29.3,27.9] sharpe -0.17 | null False | exCollapse -5.31 exTop3 -15.87 | pass False
A stress_cost12 periods 2638 gross 4.69 (NW t 1.47) fund 0.00 cost 11.05 net -6.35 | daily -19.03 CI [-44.6,10.5] sharpe -1.28 | null False | exCollapse -21.86 exTop3 -32.43 | pass False
A INFO_cost3 periods 2638 gross 4.69 (NW t 1.47) fund 0.00 cost 2.76 net 1.94 | daily 5.81 CI [-19.6,34.5] sharpe 0.39 | null False | exCollapse 2.96 exTop3 -7.60 | pass False
   by year (primary): {'2021': 5.7, '2022': -9.9, '2023': -2.7} top3: [np.str_('LUNAUSDT'), np.str_('MATICUSDT'), np.str_('DOGEUSDT')]
B primary_cost6 periods 2743 gross 1.14 (NW t 0.32) fund 0.37 cost 5.41 net -3.91 | daily -11.73 CI [-45.1,21.2] sharpe -0.70 | null False | exCollapse -11.73 exTop3 -24.63 | pass False
B stress_cost12 periods 2743 gross 1.14 (NW t 0.32) fund 0.37 cost 10.83 net -9.33 | daily -27.96 CI [-60.1,7.0] sharpe -1.66 | null False | exCollapse -27.96 exTop3 -40.86 | pass False
B INFO_cost3 periods 2743 gross 1.14 (NW t 0.32) fund 0.37 cost 2.71 net -1.20 | daily -3.61 CI [-38.0,29.6] sharpe -0.22 | null False | exCollapse -3.61 exTop3 -16.51 | pass False
   by year (primary): {'2023': 22.2, '2024': -32.0, '2025': -8.5} top3: [np.str_('MYXUSDT'), np.str_('ZECUSDT'), np.str_('WIFUSDT')]

Sweeps run: none. Read of the numbers by me (NOT a verdict, adversary pending): fails the pre-registered bar in both halves by a wide margin. Gross per period is +4.69 bps (NW t 1.47) in A and +1.14 bps (NW t 0.32) in B, against 5.4-5.5 bps of cost; funding is about zero (+0.37 in B). The null is not beaten and the NW t is far below the 2.97 needed. Daily net -2.5 and -11.7 bps at 6 bps/side; even at the informational 3 bps/side it is +5.8 then -3.6 bps/day. Compared with Y2 on the hand-picked 50-coin universe (gross +8.0 / +4.7 bps, t 2.96 / 2.58) the point-in-time gross is roughly 40% and 75% lower, which is consistent with the P6 adversary's concern that the hand-picked list inflated the lead.

## 2026-12-23 V7: adversary verdict on P7/R7
Adversary: separate subagent; given the P7 spec, build_pit.py, pit_rules.py, run_pit.py, results, the panel and the raw monthly zips (told not to read the ledger; no 2026 data exists locally).
Adversary report (verbatim):
**Verdict: Killed.** I could not break it in either direction. The kill is trustworthy for the stated bar. It rests on gross (4.7 and 1.1 bps per period) being below cost (about 5.5 bps), not on test strictness. The one caveat is that the bar is underpowered for small real edges (finding 1).

**Ranked findings**
1. **The bar is strict.** I added a constant per period to the longs' returns and subtracted it from the shorts', then ran `run_pit.evaluate` unchanged.
   - Half A passes at +10 bps added (gross about 14.7).
   - Half B fails at 14.5 and 15 because the bootstrap CI lower bound is -0.4. It passes at +15.5 added (gross about 16.6 in B, 20.2 in A).
   - So the smallest planted gross per period that passes both halves is about 16 to 20 bps. A real edge of 9 bps gross would give about 10 bps/day net and still fail on the CI and Sharpe tests.
   - This does not rescue the claim: observed gross is below cost.
2. **Gross is statistically indistinguishable from zero, and the half-A to half-B drop is noise.**
   - Standard error of mean gross is about 2.9 bps (A) and 3.6 bps (B); the median per period is -0.7 and +0.4 bps.
   - Sensitivities that were not pre-registered (my own, not part of the claim): top-10 gross 6.4 (t 2.8) in A and 3.4 (t 1.6) in B; top-30 5.6 in A and -0.3 in B; 48h lookback 10.95 (t 3.8) in A and 5.8 (t 1.6) in B.
   - The 48h result is a post-hoc cell and is not evidence of an edge. It is worth noting only because the first trace of an edge sits there.
3. **Funding is slightly mis-timed for non-8h coins, but it is immaterial.**
   - Some coins settle funding every 1h, 2h or 4h (FTT, BNX, and many later symbols). `pit_rules` charges only the settlement at i+8.
   - Charging every settlement in (i, i+8] gives funding of -0.13 bps (A) and +0.70 bps (B), against the spec's 0.00 and 0.37.
   - The sign convention (`pnl = -sum(w * rate)`, longs pay when the rate is positive) is correct, and the rate is a fraction.
4. **A few exits are stale.** 12 selected legs in A use a forward-filled exit price (none in B). Examples: LUNA (3 legs), SOL, XRP and FTM, which look like single-hour data holes. Their total effect is small.

**Checks that passed**
- Panel integrity: I compared open, close and qav against the raw zips for 9 symbols across all months (BTC, ETH, DOGE, LUNA (delisted), FTT, 1000PEPE and BNX (late-listed), WAVES, XEM and BNX (gaps)). 0 mismatches in all three columns. Timestamps are aligned on the hour, and the raw archive's millisecond-to-microsecond switch is handled. Funding matches exactly at settlement hours.
- Look-ahead: the code audit found no problem: the windows are rows i-720 to i-1, entry is open[i], and the signal ends at close[i-1]. I also zeroed the panel after 2022-05-10, 2023-03-01 and 2025-01-01 and re-ran. Weights and universes matched for all 1,388, 2,273 and 4,289 comparable periods respectively, with 0 mismatches.
- Independent recompute: my own loop gives half A gross 4.694 bps over 2,638 periods and half B 1.136 bps over 2,743 periods. The maximum per-period difference from the original is about 1e-12.
- Universe: the pool before the top-20 cut grows from 80 to 532 coins. The 20 bps filter removes only frozen or dead symbols (std of 0 bps). No stablecoin or fiat-like pair reaches the top 20. The lowest-volatility members are BTC and BNB, at about 35 to 55 bps hourly std, and they are legitimate. The filter does not bias the result. The top-20 choice matters in magnitude, as the sensitivities show, but it does not flip the sign.

**Hindsight in the earlier universe (item 7).** The evidence does not support it.
- Restricting to coins that were still alive at the end lowers gross to 3.0 (A) and 0.07 (B), not toward 8.0 and 4.7.
- Delisted-only is small and noisy: 0.26 in A and 1.51 in B.
- Y2's 8.0/4.7 versus 4.7/1.1 is a difference of about 1 standard error (A) and 1 to 2 (B). The more likely explanations are noise or the hand-picked set and its instrument. I did not check the spot-versus-perp difference.

**Prior art.** From memory only, not verified: published crypto cross-sectional momentum is mostly at weekly horizons, and 1-day horizons tend toward reversal. This is a known-weak result, not a discovery.

**Caveats on the conclusion:** the conclusion is "no detectable edge at this size", not "proven zero". The 1h exit and entry conventions are conservative. 6 bps per side is untested against real fills. All the tests are on dev data only.

Verdict recorded: Y2P Killed (known rediscovery, weak result). Survived: none.
CORRECTION to my own R7 note (nothing above edited): I wrote that the lower point-in-time gross was "consistent with the P6 adversary's concern that the hand-picked list inflated the lead". The V7 adversary's evidence does not support that: restricting to coins alive at the end lowers gross to 3.0 / 0.07 bps, delisted-only is small and noisy, and the Y2-versus-Y2P difference is only about 1 to 2 standard errors. The honest reading is that Y2's lead was most likely noise (plus a different instrument and coin set), not proven hindsight bias. I also told the user the earlier lead "looks like hindsight"; that overstated it.
Also recorded, not chased: the adversary's non-pre-registered 48h-lookback cell (gross 10.95 bps t 3.8 in A, 5.8 bps t 1.6 in B) is a post-hoc cell found on dev data. At about 5.4 bps of cost it would net roughly +5 bps/period in A and about +0.4 in B, below the 10 bps/day bar in B, so it would fail anyway. Testing it properly would be a new candidate (K = 18) and its only clean test would be the 2026 data, which has not been downloaded.
Path status: 17 candidates tested (C0, C1, C6, C2, F1, F2, F3, H1, H4, H7, X1, X2, X3, Y1, Y2, Y3, Y2P), 0 survivors. Every adversary found the kills trustworthy.
