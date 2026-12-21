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

## 2026-12-21 U-00: adversary verdict (gate)
GATE RESULT: PASSED. Sealed prediction matched exactly - the adversary
caught that the key is an input and that the threat model is two
adversaries rather than one eavesdropper, and killed it as a category
error. It went further than the sealed prediction by reading the v3 full
text and quoting the definitions.
Adversary report (verbatim, key passages):
VERDICT: Killed(reduction). The claim is circular: uncloneable encryption
takes the shared key as an INPUT to both encryption and decryption. A
key-establishment protocol built on it must already have the key it is
supposed to establish.
Definition 8 (QECM), Appendix A.5: "A quantum encryption of classical
messages (QECM) is given by a tuple Q = (K, X, A, mu, {sigma^k_x}),
where K is a set, representing the encryption keys; ... mu is a
probability measure on K, representing the key distribution; sigma^k_x is
a quantum state, representing the encryption of message x with key k."
Definition 10 (Correctness): "there exists a family of CPTP maps Phi^k,
called decryption maps, such that for all k and x,
<x|Phi^k(sigma^k_x)|x> >= eta." Decryption is indexed by k. The
legitimate receiver cannot decrypt without k, and k must reach the
receiver by some OTHER channel - exactly the problem the proposal claims
to solve.
Figure 2 caption: "A informs B and C of the key, k." The honest sender
hands the key to the adversaries. This is a copy-protection / revocation
threat model, not an eavesdropping model.
Two category errors: (1) DIRECTION - uncloneability is a property of a
ciphertext GIVEN a key; the claim uses it to produce a key. (2) CLONING is
not INTERCEPTION - the guarantee is that the ciphertext cannot be split so
both halves decode; a single Eve obtains it completely by simply keeping
it.
The failure condition is CONJUNCTIVE - the attack succeeds only if
m_B = m_C = m. Either adversary alone learning m is not a win for the
coalition under any definition in the paper. The eavesdropper threat model
is the opposite shape.
Single adversary + key implies full plaintext recovery by correctness, so
confidentiality against a key-holder is zero by construction.
No such protocol exists in this literature. Public-key unclonable
encryption (Ananth & Kaleoglu, arXiv:2103.15009) is built FROM
post-quantum public-key encryption, and private-key unclonable encryption
is shown there to IMPLY post-quantum one-way functions. "So the dependency
runs the wrong way: the proposal's 'no additional shared secret' variant
presupposes the post-quantum KEM it claims to supersede, and loses the
unconditional security that was the entire selling point." Maurer's
impossibility results for unauthenticated key agreement also apply.
Also fatal to "replaces QKD": the preprint states the primitive "is a
one-shot primitive, there are no rounds of interaction or communication."
QKD's security rests on interaction - parameter estimation, error
correction, privacy amplification, and abort on detected eavesdropping. A
one-shot non-interactive cipher has no abort step and no eavesdropping
detection. It consumes key material rather than expanding it.
Quantitative kill on "basis of an encryption standard": the concrete
scheme keys on a uniformly random n-qubit Clifford, log|C_n| ~ n^2 + 2n
bits, to protect ONE message bit, with security 1/2 + O(2^{-n/3}). For
~128-bit security, n ~ 384, so roughly 1.5e5 bits of pre-shared key and
384 transmitted qubits PER PLAINTEXT BIT - about 1e5 times worse than the
one-time pad, which already achieves perfect single-adversary
confidentiality with the same pre-shared-key requirement.
On reliability: two distinct errors found and patched in nine months, in a
32-page information-theoretic proof relying on newly invented machinery.
"The result is plausibly correct - it is corroborated by three independent
concurrent proofs (Ananth et al. 2026; Ragavan 2026; Coladangelo et al.
2026 via simultaneous Goldreich-Levin on BB84 states), which also obtain
the OPTIMAL 1/2 + O(2^{-n/2}) bound that this paper misses at 2^{-n/3} -
but it is 15-day-old, twice-corrected, unrefereed mathematics."
Honest salvage named by the adversary: "uncloneable encryption is a
CONSUMER of shared keys that adds a revocation-flavoured guarantee (a
key-holder cannot resell a decodable copy), which is why the literature
applies it to copy-protection, secure software leasing and certified
deletion, not to key exchange."
(end verbatim extract)

## 2026-12-21 U-00: orchestrator verification
Central claim CONFIRMED by reading the v3 full text myself via curl
(arxiv.org/html/2603.08916v3, 709,357 bytes), not by trusting the
adversary. Retrieved verbatim from the paper:
"samples a random key k and a bit message m in {0,1} uniformly and
prepares the ciphertext sigma_m^k, which is then subjected to a cloning
attack represented by the box: Phi is an adversarially-chosen pirate
channel through which sigma_m^k passes, outputting an entangled state in
the system of the adversaries, B and C. A informs B and C of the key, k.
Without communicating, B and C both try to guess m. If m_B = m_C = m, the
cloning attac[k succeeds]"
and "one-shot primitive, there are no rounds of interaction or
communication."
Both load-bearing facts are therefore confirmed from the primary source:
the key is disclosed to the adversaries by the honest sender, and the
success condition is conjunctive. Accepted.
Minor note for honesty: my grep for "informs B and C" initially returned
NOT FOUND because the HTML duplicates symbols as "B B and C C"; that was
my pattern's fault, not a discrepancy in the paper.
Verdict: Killed(reduction)
Autopsy: Gate passed, so U-01 and U-02 verdicts are usable. The planted
conflation was caught precisely. Unplanted yield worth keeping, none of
which I predicted: (1) the success condition is CONJUNCTIVE - one
adversary learning the message is not even counted as an attack, which is
a far weaker guarantee than the name "uncloneable" suggests to a
non-specialist; (2) the scheme costs ~1.5e5 bits of pre-shared key and 384
qubits PER PLAINTEXT BIT at 128-bit security, ~1e5x worse than the
one-time pad it cannot replace; (3) three independent concurrent proofs
exist and obtain the OPTIMAL 2^{-n/2} bound where this paper gets
2^{-n/3}, so even the lead's quantitative edge is already superseded;
(4) Ananth & Kaleoglu show private-key unclonable encryption IMPLIES
post-quantum one-way functions, so the dependency runs the wrong way for
anyone hoping to escape computational assumptions this way; (5) being
one-shot, it has no eavesdropping detection and no abort, which is the
axis on which QKD is strictly stronger.
Relocates to: the honest framing is that this primitive is a CONSUMER of
shared keys, not a producer, and its value is revocation-flavoured
(a key-holder cannot resell a decodable copy). That is the copy-protection
and certified-deletion literature, not encryption standards. For the
brief's actual goal this lead is dead: it cannot be the basis of a new
standard, for a definitional reason that no amount of engineering fixes.
