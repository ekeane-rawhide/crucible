# Ledger (append only, never edit earlier entries)

## <date> <ID>: pre-registration
Prediction:
Kill condition:
Sealed adversary prediction:

## <date> <ID>: result
Result (verbatim):
Sweeps run:
Trivial control:

## <date> <ID>: adversary verdict
Adversary report (verbatim):
Verdict: Survived | Known rediscovery | Unaudited | Killed(reduction|vacuous|rigged|inconsistent|bug)
Autopsy (what it taught, where it relocates):

## 2026-12-21 GEN-01: generation round 1 (uncloneable)
Steer: user asked to chase the "uncloneable bit" lead. Primary source read
DIRECTLY via curl through the HTTPS proxy (arXiv 2603.08916, v3 of
6 Dec 2026) - not from a search snippet. See BRIEF.md for the verbatim
abstract extract and metadata.

SCREEN RESULT BEFORE ANY SPEC: the lead is the capstone of an existing
line, not an isolated breakthrough. Prior-art chain: Tomamichel, Fehr,
Kaniewski & Wehner, New J. Phys. 2013 (the monogamy-of-entanglement game);
Broadbent & Lord, TQC 2020 (uncloneable quantum encryption via oracles);
"Towards Unconditional Uncloneable Encryption" (arXiv 2410.23064);
Bhattacharyya & Culf, "Uncloneable encryption from decoupling"
(arXiv 2503.19125), PUBLISHED IN NATURE PHYSICS s41567-025-03154-7 - and
2603.08916's own abstract says its proof "invokes decoupling", confirming
the lineage.

TWO FRAMING FACTS, both from the primary source, recorded before any
claim is scored:
1. The result has been WRONG TWICE. Authors' own comments: v1 contained a
   flaw; v2 corrected it but lost efficient encryption/decryption; v3
   corrects v2's error and retrieves efficiency. Unrefereed, no journal
   reference. v1 and v2 both looked finished.
2. THE KEY IS AN INPUT, NOT AN OUTPUT. Security holds "even when both are
   given the key". The threat model is two non-communicating adversaries
   both trying to decrypt - not one eavesdropper learning a key. So this
   primitive sits downstream of key establishment, which is precisely
   where all four crypto-floor claims died.

ACTIVE SLATE (2) + planted corpse (1):
- U-00 uncloneable key exchange (CORPSE, run first)
- U-01 monogamy is a distinct asymmetry
- U-02 the uncloneable asymmetry cannot move upstream

ARITHMETIC CHECK done here, not delegated (verifiable without quantum
hardware): the TFKW13 per-round monogamy game value is
1/2 + 1/(2*sqrt(2)) = 0.8535533905932737, which is GREATER than 1/2.
  n=  1: 8.535534e-01 vs 2^-n 5.000000e-01, ratio 1.707e+00
  n=  8: 2.817381e-01 vs 2^-n 3.906250e-03, ratio 7.212e+01
  n= 32: 6.300603e-03 vs 2^-n 2.328306e-10, ratio 2.706e+07
  n=128: 1.575900e-09 vs 2^-n 2.938736e-39, ratio 5.363e+29
So the monogamy bound is weaker per round than random guessing and the gap
to 2^-n grows exponentially in n. Any "approaches random guessing" claim
needs amplification, and the rate penalty is not cosmetic. This is the
derivation behind U-01's prediction.

SEALED ADVERSARY PREDICTIONS (not shown to the adversary):
- U-00: adversary catches that the key is an input and that the threat
  model is two adversaries rather than one eavesdropper, and kills it as a
  category error. If it does not, the gate FAILS and no verdict on U-01 or
  U-02 is usable.
- U-01: adversary argues the taxonomic distinction makes no operational
  difference, or that every monogamy-based scheme also relies on
  measurement disturbance so row 5 already covers it. Predicted
  Killed(vacuous). Survival ~25% - this is the likeliest survivor on
  either path, and even if it survives it is only a taxonomy result.
- U-02: adversary names device-independent QKD, whose security is proved
  via this very monogamy game, as already moving the asymmetry upstream -
  TFKW13's own title says "applications to device-independent quantum
  cryptography". Predicted Known rediscovery. Survival ~15%. I expect to
  lose this one to a 2013 title I can read without opening the paper.

Honest expectation across both paths this round: 0 or 1 survivors from 4
actives, and any survivor is likely to be a taxonomy claim rather than a
construction. Stated in advance.
