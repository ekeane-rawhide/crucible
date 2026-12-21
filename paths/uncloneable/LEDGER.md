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

## U-02 adversary verdict (independent subagent, no stake)
Verdict: Killed(bug)
Both of U-02's own kill conditions fire, and the mechanism contains a
false implication.
1. DIQKD already does it. TFKW13 (arXiv:1210.4359, NJP 15:103002) prove
   that standard BB84 key distribution is secure with a fully untrusted
   receiving device, with the monogamy-of-entanglement game as the
   security basis. Cervero-Martin & Tomamichel (arXiv:2312.04079) give a
   general DIQKD protocol whose information-theoretic security is proved
   "based solely on the monogamy-of-entanglement property". Key
   establishment from monogamy exists; the impossibility is false.
2. The predicted separating example does not exist. In the published
   cloning experiment (Broadbent-Lord Def 7/8; Ananth-Kaleoglu Def 11)
   the cloning adversary A holds the ciphertext WITHOUT the key, and k is
   revealed only to B and C. If a single keyless adversary outputs m with
   probability p, take A = that adversary and let it copy its classical
   guess to both registers; B and C echo it. Win probability = p, so
   t-unclonable security forces p <= 2^{-n+t} + negl. Uncloneability
   therefore implies single-adversary one-wayness with the same bound.
   For the ideal case BL Theorem 12 goes further: 0-uncloneable security
   (constant message size) implies uncloneable-indistinguishable
   security, which implies indistinguishable security.
3. The published primitive is a conjunction, not a weakening.
   Ananth-Kaleoglu Def 13-15: a scheme is called unclonable encryption
   only if it satisfies indistinguishable/semantic security AS WELL AS
   unclonable security. Gottesman (quant-ph/0210062) states the same in
   words: Eve "not only cannot read the encrypted message, but she cannot
   copy it down".
Residual grain of truth, already published: one-wayness-based
unclonability does not imply one-time IND-CPA (Kitagawa-Nishimaki,
arXiv:2302.09836, footnote 2), and BL Sec 4.1 exhibit a scheme with
non-trivial uncloneable security that is not uncloneable-indistinguishable
secure. That is a partial-leakage gap at t > 0, not "one adversary always
succeeds".
Separate point U-02 conflates with its claim: QKD/DIQKD needs an
authenticated classical channel, so it is key EXPANSION from a short
prior secret. Key agreement over a fully unauthenticated channel is a
known, characterised problem (Maurer-Wolf, IEEE Trans. IT 49(4):832-838,
2003, simulatability condition) and is independent of monogamy.

## 2026-12-21 U-02: adversary verdict
Adversary report (verbatim, key passages):
VERDICT: Killed(bug). U-02 dies on both of the kill conditions its own
spec names, and its stated mechanism contains a false implication. The
prediction ("a separating example exists") is refuted, not merely
unsupported.
STRONGEST KILL - the mechanism's central implication is provably
backwards. The claim asserts: "a scheme in which a single adversary always
succeeds, but two never both succeed, satisfies uncloneability." No such
scheme exists, because the cloning experiment quantifies over ALL channels
phi. In the published definitions - Broadbent-Lord Def 7/8
(arXiv:1903.00130) and Ananth-Kaleoglu Def 11 (arXiv:2103.15009) - the
cloning adversary A receives the ciphertext WITHOUT the key; k is revealed
only to B and C in phase 2. Verbatim from Ananth-Kaleoglu Def 11: "In
phase 2, B and C are not allowed to communicate. The key k is revealed to
both of them... The adversary wins iff m_B = m_C = m."
So: if a single keyless adversary recovers m with probability p,
instantiate A as that adversary, have it COPY its classical output into
both the B and C registers, and let B, C echo it. Win probability is
exactly p. Hence t-uncloneable security forces p <= 2^(-n+t) + negl.
Uncloneability DOES bound the single adversary, with the identical bound.
Classical information is free to duplicate, so a conjunctive condition
over copyable outputs is not weaker than the single-party condition.
For the ideal case the implication is a theorem in the very paper the path
cites: BL Theorem 12 - "If S is 0-uncloneable secure and has constant
message size... then it is also uncloneable-indistinguishable secure" -
with BL's remark that "uncloneable-indistinguishable security implies
indistinguishable security." That is precisely the path's own stated kill
condition.
The premise also misreads the primitive's name: Ananth-Kaleoglu Def 13 -
"A QECM otUE is called a one-time unclonable encryption scheme if it
satisfies one-time indistinguishable security (Definition 8) AS WELL AS
unclonable security (Definition 11)". Gottesman's original
(quant-ph/0210062) says the same in prose: Eve "not only cannot read the
encrypted message, but she cannot copy it down for later decoding."
Confidentiality is a conjunct of the published definition, not something
the definition omits.
DECISIVE QUESTION 1 - yes, DIQKD already does this. TFKW13 (arXiv
1210.4359, New J. Phys. 15:103002): the parallel-repetition result
"implies security for standard BB84 quantum key distribution when the
receiving party uses fully untrusted measurement devices, i.e. we show
that BB84 is one-sided device independent." Fully device-independent, even
more on the nose: Cervero-Martin & Tomamichel, "Device independent
security of quantum key distribution from monogamy-of-entanglement games"
(arXiv:2312.04079) - "Based solely on the monogamy-of-entanglement
property, we provide a simple proof of information theoretic security of
our protocol." So the asymmetry moved upstream in 2013 and was generalised
in 2023. The impossibility is false as stated.
Authentication caveat, precise and does NOT rescue the claim: QKD/DIQKD
requires an authenticated classical channel; with Wegman-Carter
authentication that needs a short pre-shared secret, so QKD is strictly
key EXPANSION, not agreement from literally nothing. But this is textbook
and INDEPENDENT of monogamy. Key agreement over a fully unauthenticated
channel is a characterised classical problem - Maurer & Wolf, "Secret-key
agreement over unauthenticated public channels II: the simulatability
condition", IEEE Trans. Inf. Theory 49(4):832-838 (2003). Rewriting U-02
that way would make it True-but-trivial and 23 years old, and would say
nothing about uncloneable encryption.
Separating example: ruled out, not merely unfound. The predicted
"publishes the key and relies on monogamy alone" form is self-defeating -
with the key public, A decrypts and copies, so t = n, which BL explicitly
call the trivial case.
Vacuity: the abstract observation that a conjunctive condition does not
imply a single-party one is trivial and needs no result; here it is worse
than vacuous - it is FALSE for this particular conjunction, because the
outputs are classical and copyable. Killed(vacuous) would be too generous.
Prior art residue: Kitagawa-Nishimaki (arXiv:2302.09836) footnote 2 -
"indistinguishability-based unclonability for unclonable encryption
implies (one-time) IND-CPA security, but one-wayness-based unclonability
does not." A known OW-vs-IND gap at t > 0, nothing like "a single
adversary always succeeds."
FAIRNESS NOTE from the adversary: "the earlier U-01 autopsy observation
that the success condition is conjunctive is correct as a reading of the
game; the error is the inference that the conjunctive condition is
therefore STRICTLY WEAKER than single-adversary confidentiality. It is
not, for copyable outputs, and the published primitive conjoins
IND/semantic security regardless."
Caveat recorded: Maurer-Wolf 2003 cited from search summary and dblp, not
full text.
(end verbatim extract)

## 2026-12-21 U-02: orchestrator verification AND SELF-CORRECTION
DIQKD claim CONFIRMED by fetching both abstracts myself via curl.
arXiv 2312.04079, title verbatim: "Device independent security of quantum
key distribution from monogamy-of-entanglement games", abstract verbatim:
"Based solely on the monogamy-of-entanglement property, we provide a
simple proof of information theoretic security of our protocol." It also
reports robustness to depolarizing noise up to about 2.2%.
arXiv 1210.4359 abstract verbatim: "we show that it implies security for
standard BB84 quantum key distribution when the receiving party uses fully
untrusted measurement devices, i.e. we show that BB84 is one-sided device
independent." Accepted.
Sealed prediction outcome: MATCHED EXACTLY. GEN-01 predicted the adversary
would name device-independent QKD as already moving the asymmetry
upstream, citing TFKW13's own title, and predicted Known rediscovery at
~15% survival. The verdict is harsher than predicted - Killed(bug) rather
than Known rediscovery - because the mechanism was not merely unoriginal
but contained a false implication.
SELF-CORRECTION, recorded because I stated the error to the user. In the
U-00 autopsy I wrote that the conjunctive success condition is "a far
weaker guarantee than the name uncloneable suggests to a non-specialist",
and I repeated that to the user. THAT INFERENCE IS WRONG. The copy-and-
echo reduction refutes it: in the cloning game the adversary A holds the
ciphertext WITHOUT the key, so if a keyless A recovers m with probability
p it can copy that classical output into both the B and C registers and
have them echo it, winning with probability exactly p. Uncloneable
security therefore bounds the single keyless adversary with the same
bound. My statement conflated two different adversaries: the keyless one
in the cloning game, and the key-holding one who trivially decrypts by
correctness. The observation that the condition IS conjunctive stands; the
conclusion I drew from it does not. The earlier entry is left unedited
above, per CLAUDE.md, with this correction below it.
Verdict: Killed(bug)
Autopsy: Taught that I reasoned about a security definition without
checking which party holds the key in which phase - the same class of
error as the C-03 custody model, where I also silently assumed the
favourable arrangement. That is twice in one session. Unplanted yield:
(a) BL Theorem 12 and the Ananth-Kaleoglu definitions show confidentiality
is a CONJUNCT of the published primitive, so uncloneable encryption was
never missing it; (b) monogamy-based DIQKD is robust to ~2.2%
depolarizing noise, the first such bound for general attacks on magic-
square-based QKD, which is a concrete figure for how far upstream the
asymmetry actually reaches; (c) Kitagawa-Nishimaki record a real OW-vs-IND
gap at t > 0, which is the genuine and much narrower version of what I was
grasping at.
Relocates to: nowhere on this path. Monogamy as a key-establishment
resource is occupied territory - 2013 for one-sided DI, 2023 for fully DI.
The uncloneable path is closed.

## 2026-12-21 U-01: adversary verdict
Adversary report (verbatim, key passages):
VERDICT: Known rediscovery. The distinction is real - monogamy genuinely
is not reducible to no-cloning - but this is stated in print, in almost
exactly your words, in the standard reference literature. Your mechanism
paragraph is a paraphrase of the motivating paragraph of
Poremba-Ragavan-Vaikuntanathan.
STRONGEST KILL. Poremba, Ragavan, Vaikuntanathan, "Cloning Games, Black
Holes and Cryptography", arXiv:2411.04730v4, section 1, verbatim: "These
cryptographic applications require one to prove unclonability guarantees
that are much stronger than those implied by the no-cloning theorem, or
even stronger variants... Take the example of unclonable encryption, where
a classical message is encrypted into a quantum state, which an
adversarial cloner Phi then operates on arbitrarily and forwards to two
isolated adversaries B and C. Later, the decryption key is revealed and B
and C attempt to recover the original message; they win if they both
succeed. The adversaries will certainly succeed if Phi can clone a
ciphertext state, but Phi could also conceivably succeed by generating two
completely different states that merely reveal enough information to later
decrypt. The no-cloning theorem and even its approximate variants can only
rule out the first type of attack."
THE LOGICAL RELATIONSHIP IS POINTING THE WRONG WAY. The literature treats
quantitative no-cloning as a STRICT SPECIAL CASE of monogamy, not as an
independent axis. PRV Appendix A: cloning games "can be recast as a
particular variant of a monogamy of entanglement game"; the restriction is
that rho_ABC must be the normalized Choi state of a cloning channel
instead of arbitrary - "this is the main way in which cloning games deviate
from the monogamy of entanglement setting". PRV Remark 1/7: "approximate
t -> t+1 no-cloning emerges as a special case of our one-query cloning
game". So {no-cloning statements} is a proper subset of {monogamy
statements}. Monogamy is a strengthening ALONG THE SAME AXIS. "A row that
strictly contains an existing row is a refinement of that row, not a
twelfth dimension. Your own table already carries 'measurement
disturbance & no-cloning' - the honest edit is to rename that row, not add
one."
At the qualitative level the two are outright EQUIVALENT for
distinguishable particles (arXiv:2102.00780 Appendix B proves both
directions; quant-ph/0606022 links them via the Jamiolkowski isomorphism).
The separation exists only QUANTITATIVELY, in game values - not at the
level of principle, which is the level a taxonomy row lives at.
MEASUREMENT DISTURBANCE ALREADY DOES THE WORK. TFKW's own abstract
attributes the bound to "the uncertainty principle AND the monogamy of
entanglement", and the bound is computed from basis overlap: in the BB84
game ||A B|| = 1/sqrt(2), hence omega <= 1/2 + 1/(2 sqrt 2). "The number
0.8536 IS |<0|+>|^2 repackaged - the complementarity of the two bases,
nothing else." The only new ingredient is the split-adversary game
structure, which is an assumption about adversary TOPOLOGY, not a physical
resource - and the table already has a row for that ("distributed trust").
So the proposed row decomposes as (existing physics row) x (existing
structure row).
SHARPEST SINGLE DATA POINT: at n=1 the BB84 monogamy game value coincides
numerically with the optimal cloning fidelity. The optimal 1->2
phase-covariant cloner for equatorial qubits achieves F = 1/2 + 1/sqrt(8)
= 0.8535533905932737 (Bruss, Cinchetti, D'Ariano, Macchiavello,
quant-ph/9909046, PRA 62 012302) - the same paper that identifies it as
the optimal individual BB84 eavesdropping attack. "Whatever separates
monogamy from no-cloning, it is invisible at n=1; it lives entirely in how
the n-fold game composes."
ARITHMETIC RIGHT, INTERPRETATION WRONG, AND THE QUANTITY IS THE WRONG ONE.
All numbers verify to every digit. Three interpretive defects:
(i) "the per-round bound is WEAKER than random guessing" - two errors.
2^-n is NOT random guessing; independent random guesses win with 4^-n.
2^-n is the COLLUSIVE trivial strategy where B and C pre-agree on one
fixed string. And "weaker" implies slack in the bound; there is none -
PRV: "and in fact this is tight; [TFKW13] exhibits a simple strategy
achieving this bound." 0.8536^n is the true optimum, not a lossy
certificate.
(ii) "a rate penalty requiring amplification" - wrong mechanism. The
consequence is a min-entropy rate of 0.228 bits per qubit, consumed by
ordinary privacy amplification; the n-fold game IS already the parallel
repetition, so there is no further amplification step to invoke.
(iii) WRONG QUANTITY FOR MY OWN MECHANISM. 0.8536^n is the generic MoE
bound with arbitrary adversarial rho. The operationally relevant game for
unclonable encryption is the rho-restricted cloning-game variant, where
PRV state the TFKW route is "too lossy". Ananth-Kaleoglu exhibit a cloning
attack winning with 0.71^n against a class including Broadbent-Lord, and
0.75^n against Broadbent-Lord specifically. "So the true value of the game
your mechanism describes is pinned only to roughly [0.71^n, 0.85^n] and is
UNKNOWN. Your 'derivation' quotes an upper bound for a different, larger
game as if it were the primitive's rate."
WHAT WOULD CHANGE IN PRACTICE: nothing. "A taxonomy row earns its place by
predicting a primitive or an impossibility that the other rows' union does
not; this one predicts unclonable encryption, which was built in 2020 by
people using this exact reasoning." The field has operated with the
distinction explicit since Broadbent-Lord (TQC'20) and
Ananth-Kaleoglu-Liu, "Cloning Games: A General Framework for Unclonable
Primitives" (CRYPTO 2023, ePrint 2023/128).
PRIOR ART FOR THE ENUMERATION ITSELF: no single paper enumerates
cryptographic resource asymmetries in the 11-row form, so the TABLE is not
directly pre-empted. But its relevant quadrant is: Sattath, "Uncloneable
Cryptography" (arXiv:2210.14265); Broadbent-Schaffner, "Quantum
Cryptography Beyond Quantum Key Distribution" (Des. Codes Cryptogr. 2016,
arXiv:1510.06120), which classifies resource assumptions. Also:
bounded-quantum-storage is the noise-free special case of noisy storage -
"i.e. two of your existing rows are themselves nested, so the table's
independence discipline was already loose before this proposal."
FOR THE RECORD, the one genuine independence result found, in the OPPOSITE
direction to the claim: arXiv:2102.00780 reports that for INDISTINGUISHABLE
PARTICLES "the no-cloning theorem remains valid, but maximal entanglement
can be shared violating MoE". "If a defensible row exists here, it rests
on that paper, not on TFKW13."
(end verbatim extract)

## 2026-12-21 U-01: orchestrator verification
Checked the adversary's sharpest point myself rather than accepting it.
CONFIRMED, and it is worse than the adversary stated: the two quantities
are not merely numerically coincident, they are ALGEBRAICALLY THE SAME
EXPRESSION.
  monogamy game value  1/2 + 1/(2*sqrt(2)) = 0.8535533905932737
  optimal cloning fid. 1/2 + 1/sqrt(8)     = 0.8535533905932737
  identical? True, because 1/(2*sqrt(2)) == 1/sqrt(8)
  both equal cos^2(pi/8)                   = 0.8535533905932737
  log2(value) = -0.22844669683638807, i.e. 2^(-0.228 n), matching PRV
So at n=1 the number I offered as evidence for a distinction between
monogamy and no-cloning is the optimal cloning fidelity, written
differently. The number was arguing against me.
Also CONFIRMED my baseline error:
  collusive trivial strategy at n=8: 2^-n = 3.906250e-03
  independent random guessing at n=8: 4^-n = 1.525879e-05
I called 2^-n "random guessing". It is the collusive floor, where B and C
pre-agree on one string. Independent guessing is 4^-n. Accepted.
Verdict: Known rediscovery
Sealed prediction outcome: MATCHED. GEN-01 predicted the adversary would
argue the taxonomic distinction makes no operational difference, or that
row 5 already covers it because every monogamy scheme also relies on
measurement disturbance. Both fired, and the second was demonstrated from
TFKW's own bound being a basis-overlap computation. I rated this the
likeliest survivor on either path at ~25%; it did not survive.
Autopsy: Taught that I treated a CONTAINMENT as an INDEPENDENT AXIS. The
relationship is {no-cloning} subset of {monogamy}, so the honest edit to
ASYMMETRIES.md is to rename row 5, not add row 12. Unplanted yield:
(a) the 0.8536 figure is basis complementarity repackaged, and is
identical to the optimal phase-covariant cloning fidelity, so my own
evidence pointed the other way; (b) the bound is TIGHT, not slack, so no
sharper analysis can improve it - only a different game can, which is what
PRV did with binary phase states reaching O(2^-n); (c) the operationally
relevant game value for unclonable encryption is UNKNOWN, pinned to about
[0.71^n, 0.85^n], and I quoted a bound for a larger game as if it were the
primitive's rate; (d) two existing rows of my own table are already nested
(bounded quantum storage is noise-free noisy storage), so the table's
independence discipline was loose before this claim;
(e) for INDISTINGUISHABLE PARTICLES no-cloning holds while monogamy can be
maximally violated (arXiv:2102.00780) - a genuine independence result, in
the opposite direction to my claim, which I did not know and did not use.
Relocates to: if any defensible separate row exists it rests on the
indistinguishable-particles result, not on TFKW13. That is a physics claim
about a regime, not a cryptographic construction, and under the user's
hard-novelty directive it is also already published.

--- ROUND 3 / ADVERSARY RESULT (appended; nothing above edited) ---
Claim under attack: MoE maximal violation for indistinguishable particles
(Paul, Das & Banerji, PRA 104, 010402 (2021); arXiv:2102.00780) implies
no-cloning also fails there, so BB84/QKD/uncloneable encryption have an
unnoticed gap. Prediction: an explicit cloning map follows.
Verdict: Killed(inconsistent)
Primary source read: arXiv:2102.00780v1 PDF, full text incl. Appendices
B-E. The paper states the opposite of the conclusion in its own abstract:
"Our result removes the restriction on the shareability of quantum
entanglement for indistinguishable particles, without contradicting the
no-cloning theorem." Discussion: "for indistinguishable systems, the
no-cloning theorem remains more fundamental than MoE and the former does
not necessarily imply the latter."
Prior-art refutation of the prediction: Das, Paul & Banerji, PRA 102,
052401 (2020); arXiv:2101.10089 - "no unit fidelity quantum teleportation
using indistinguishable particles. If either of these is possible, then
the no-signaling principle would be violated." The cloning construction of
Appendix B runs on unit-fidelity teleportation, which is a published no-go
in exactly the regime invoked. No cloning map follows.
Structural kill: the violating configuration has A = spin at s1 (Alice),
B/C = spin and path at s2 (Bob) - two spatial modes, not three parties -
and the two unit concurrences hold under mutually exclusive measurements
("the measurement is done either in spin DoF or in Path DoF", Fig. 4), so
they are not co-existing marginals of one tripartite state.
QKD kill: the paper itself says measures "monogamous for distinguishable
particles are also so for systems of indistinguishable particles, where
A, B, and C are distinct spatial locations with one particle each" - which
is the QKD geometry. Proofs assume addressable separated modes plus a
Fock-to-qubit squashing model (arXiv:0804.3082), not non-identical
particles; bosonic multiphoton effects are handled explicitly.
