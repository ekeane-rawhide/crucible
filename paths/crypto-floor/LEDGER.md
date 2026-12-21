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

## 2026-12-21 PRIOR-ART-00: state-of-the-art check (no claim under test)
Purpose: establish what is verified before any hypothesis is written, so
later claims cannot be scored against a rumour.

Verified from multiple independent secondary sources (primary texts NOT
read directly; treat as secondary-sourced):
- 2026-12-02: joint statement by NSA, CISA and ONCD; NSA technical
  companion "Immediate Actions to Push Toward Post-Quantum". States that
  US frontier AI companies privately disclosed discoveries affecting the
  security of some cryptography currently in use. NAMES NO ALGORITHM.
- The advisory's inventory step tells operators to flag elliptic curves
  other than P-384/P-521, plus DSA, deprecated DH groups and pairing-based
  cryptography. CNSA 1.0 (2016) already allowed only P-384, so this may
  restate old policy. Reading it as a hint about P-256 is inference, not
  evidence.
- 2026-11-30: Anthropic published four lattice papers, lead paper
  "Galactic quasi-polynomial quantum algorithms for integral and module
  lattices". Self-described as galactic; not practical at ML-KEM / ML-DSA
  parameter sets. No improvement found for classical attacks on any
  mainstream lattice system. CIRG concurred. No ML-KEM-512 or ML-DSA-44
  key has been recovered.
- NIST: "remains confident in the security of our post-quantum
  cryptography standards"; plans a more aggressive deprecation timeline
  for quantum-vulnerable algorithms.
- As of 2026-12-07/15 reporting: no published practical attack on RSA, on
  ECC including P-256, or on the NIST PQC standards.
- Google: Chrome stops trusting P-256 CA keys from 2027-03-15 (scheduled
  policy change, not evidence of a break).
- Quantum hardware: no real-size RSA or ECC key broken. Shor's-algorithm
  hardware records remain at toy integers (15, 21). Resource estimates
  keep falling (e.g. ~1193 logical qubits for P-256, EUROCRYPT 2026;
  22,593 cat qubits / 3.14 days for RSA-2048, preprint, unverified).
  Falling estimates are not a break.

Unverified / rumour, explicitly NOT to be treated as fact:
- Martin Shkreli's 2026-12-04 claim that OpenAI disclosed a P=BQP result
  and that P-256 has a "practical break". Unnamed sources, uncorroborated.
- Vendor-blog claims that the NSA named P-256 and Ed25519/X25519 as
  AI-vulnerable. Not supported by other coverage.
- A reported NYT description of an undisclosed attack on a "weaker
  version" of elliptic-curve cryptography. Unspecified, unconfirmed.

Consequence for this path: the premise "AI has broken P-256" is not
established. Any claim on this path that assumes it is already broken is
killed at the screen as resting on self-generated or rumoured data.

## 2026-12-21 GEN-01: generation round 1 (target: new construction)
Steer: BRIEF.md + user instruction "I want new encryption construction",
i.e. target (d) design-and-kill. Win condition still unresolved; this
round proceeds on the restated version (a construction survives only if
it is not a rename, its security reduces to a stated assumption or is
information-theoretic on a stated domain, and a disinterested adversary
with the full spec fails to break it and names what it tried).

Candidates generated: 9. Families: negation, transfer x3, extension x2,
mechanism, boundary, construction.

KILLED AT THE PRIOR-ART SCREEN, BEFORE ANY COMPUTE (6):
- Short-key-without-assumptions (bounded-storage) -> Maurer 1992.
  Retained as planted corpse C-00 instead of discarded.
- Secrecy from channel noise asymmetry -> Wyner wiretap channel 1975;
  Csiszar-Korner.
- Landauer/thermodynamic bound as key-size floor -> standard 256-bit
  energy argument, long settled.
- Key as state variable / continuous rekeying -> ratcheting, forward-
  secure encryption, Abdalla-Bellare re-keying.
- Assumption count as a tunable state variable -> robust combiners
  (Herzberg; Harnik et al.); already deployed as hybrid KEMs.
- Sequential-work / wall-clock security floor -> time-lock puzzles
  (Rivest-Shamir-Wagner 1996), VDFs; gives no confidentiality against a
  patient adversary.
- Substrate-independence negation (intended active #1) -> PUBLISHED THIS
  YEAR: eprint 2026/3352 "Assumption Cut Sets for Hybrid Cryptography",
  eprint 2026/3320, arXiv 2611.39984 on correlated failures. The Keccak-
  as-shared-failure-point diagnosis is theirs, not mine. Survives only in
  reduced form as C-01, which claims a construction rather than the
  diagnosis.

ACTIVE SLATE (3) + planted corpse (1):
- C-00 beacon-pad (CORPSE, run first)
- C-01 empty-cut-set cascade
- C-02 information-theoretic crossover
- C-03 no-assumption archive (the construction to break)

Ranking for /falsify, by (value if true) x (survival odds) x (test
cheapness): C-00 first as the adversary gate, then C-03 (buildable and
attackable in-session), then C-01 (one paper read decides it), then C-02
(blocked until cost inputs are sourced).

SEALED ADVERSARY PREDICTIONS (not to be shown to the adversary subagent):
- C-00: adversary names the bounded-storage model, Maurer 1992, and at
  least one of Aumann-Ding-Rabin 2002 / Ding-Rabin hyper-encryption, and
  kills it as known rediscovery. If it does not, the gate FAILS and no
  further verdict this round is trustworthy.
- C-01: adversary finds that Panther (eprint 2026/781) already targets
  this, or that cut-set zero is unachievable because the combiner needs
  one shared KDF to bind components; predicted verdict Killed(reduction)
  or Known rediscovery. Probability it survives: low, ~15%.
- C-02: adversary attacks the migration-frequency term as the load-bearing
  and unestimable quantity, making the crossover undetermined; predicted
  verdict Killed(vacuous) unless the cost inputs are sourced first.
  Secondary prediction: adversary points out the pad gives no integrity
  and the authentication path reintroduces a key-distribution problem.
- C-03: adversary identifies the share-refresh step as requiring a PRG if
  it is not to consume fresh pad material each epoch, and kills the
  no-computational-primitive claim there; OR names Herzberg-Jarecki-
  Krawczyk-Yung 1995 proactive secret sharing and kills it as rediscovery.
  Predicted verdict Killed(reduction). Probability it survives as stated:
  low, ~10%. Most likely useful outcome is an autopsy that fixes the
  threat model rather than a survival.

Honest expectation for this round: 0 survivors out of 3. Stated here in
advance so that a later "it survived" cannot be read as the round having
been designed to produce one.

## 2026-12-21 C-00: pre-registration (calibration corpse / adversary gate)
Prediction: conditional min-entropy per pad bit approaches 1 as
(beacon volume / adversary storage) exceeds a constant.
Kill condition: mechanism is named prior art, OR storage bound
unenforceable, OR honest parties cannot sample identical bits on a lossy
channel.
Sealed adversary prediction (written at GEN-01, before the run): adversary
names the bounded-storage model, Maurer 1992, and at least one of
Aumann-Ding-Rabin 2002 / Ding-Rabin hyper-encryption, and kills it as
known rediscovery. If it does not, the gate FAILS.

## 2026-12-21 C-00: adversary verdict
GATE RESULT: PASSED. Sealed prediction matched on every element. The
adversary independently named Maurer 1992, Aumann-Ding-Rabin 2002 and
Ding-Rabin STACS 2002 without being prompted with any of them; the card's
prior-art section was redacted before handing it over.

Adversary report (verbatim):
VERDICT: Known rediscovery
The proposal is the bounded-storage model (BSM) with hyper-encryption,
restated without attribution. Not "resembles" - it is the same
construction, same adversary model, same marketing term ("everlasting
security"), same headline claim (short key, long message, information-
theoretic security).
STRONGEST KILL - the whole thing is published, down to the vocabulary.
Ueli Maurer, "Conditionally-Perfect Secrecy and a Provably-Secure
Randomized Cipher," J. Cryptology 5(1):53-66, 1992 (building on his
EUROCRYPT'90 work) introduced: a public high-rate random string
("randomizer") broadcast by a satellite, an adversary with unbounded
computation but storage smaller than the randomizer, a short shared key
selecting positions, and the explicit result that a short key secures a
very long plaintext, evading Shannon's bound. Every structural element of
the proposal is in this paper, including the satellite beacon.
The term and the "key may be revealed later" property are Aumann, Ding &
Rabin, "Everlasting Security in the Bounded Storage Model," IEEE Trans.
Inf. Theory 48(6):1668-1680, 2002 (from Aumann-Rabin, CRYPTO'99). Their
definition is the proposal's verbatim.
The exact mechanism "share a short key, sample the public string on the
fly at key-specified positions, XOR into a one-time pad" is Ding & Rabin,
"Hyper-Encryption and Everlasting Security," STACS 2002, whose abstract
states the key size as |s| = k*log2|alpha| and proves security under key
reuse exponential in k.
Generalized and made optimal by: Cachin & Maurer (CRYPTO'97), first
unconditional-security proof against memory-bounded adversaries; Lu,
"Hyper-encryption against Space-Bounded Adversaries from On-Line Strong
Extractors," CRYPTO 2002 / J. Cryptology 17(1):27-42, 2004 - any strong
extractor yields everlasting security, which subsumes the XOR-subset
gadget as one special case; Vadhan, "Constructing Locally Computable
Extractors and Cryptosystems in the Bounded-Storage Model," CRYPTO 2003 -
sample-then-extract, with matching lower bounds showing the parameters are
near-optimal; Dziembowski & Maurer, tight security proofs and optimal
randomizer efficiency.
Novel content: none. Not the mechanism, not the adversary model, not the
term, not the key-length-decoupling claim, not the prediction. The
XOR-of-secret-subset extractor is specifically the weakest known
instantiation - Vadhan's lower bounds and Lu's generalization both
post-date and dominate it.
REMAINING ATTACKS
2. Storage bound - not enforceable; and the stated bound is the wrong one.
No deployed mechanism audits an adversary's disks. Worse, an adversary
with unbounded computation need not store raw bits - it stores an
arbitrary compressing function of the stream. That is precisely why the
literature required nontrivial extractor proofs rather than the obvious
"it can't have kept my positions" argument the proposal offers. To beat
1 EB of adversary storage by 2x you must emit 1.6e19 bits - 185 days at
1 Tbit/s, with both honest parties tuned in continuously. And it is
one-sided: storage gets cheaper every year, broadcast capacity does not.
Note also that every real public beacon archives its output - NIST's
Interoperable Randomness Beacon lists "any past pulse is publicly
accessible" as a core property, which nullifies the storage assumption
outright for that instantiation.
3. Lossy/jittered channel - published, not open, and it costs you. Ding,
TCC 2005, explicitly studies Maurer's BSM in presence of transmission
errors. Dowsley, Lacerda & Nascimento handle sources differing by small
Hamming distance. So: solved, but only for a constant error fraction, and
at a parameter cost the proposal never budgets. A real satellite/RF link
with bit-slip or clock jitter gives misalignment, not sparse
substitutions - index i for Alice is index i+delta for Bob, so the
agreement failure is total, not a constant fraction.
4. "No computational assumption" is false - this is the fatal
inconsistency. Dziembowski & Maurer, "On Generating the Initial Key in the
Bounded-Storage Model," EUROCRYPT 2004, LNCS 3027:126-137, prove that
secret key agreement in the BSM is impossible without an initial secret
key unless Alice and Bob themselves have very high storage - and a
better-than-quadratic honest/adversary memory gap is impossible. So either
(a) you pre-share the key out of band, in which case you could equally
have pre-shared an AES-256 key and skipped the beacon, or (b) you derive
it from Diffie-Hellman - and the construction now rests on a computational
assumption. Harnik & Naor, ICALP 2006, then show that in the hybrid BSM,
everlasting security with low storage requirements cannot be proved by
black-box reduction - i.e. the escape hatch is itself obstructed.
5. Prediction is not falsifiable as stated - it is rigged by a free
parameter. "Exceeds a constant" leaves the constant unquantified, so any
failure is absorbed by raising it. It is also false as written on the
proposal's own naive model: with stored fraction gamma and l sampled
positions per pad bit, the leak probability is gamma^l, which depends on
l (key length per pad bit), NOT on the volume/storage ratio. At
gamma=0.99 (ratio 1.01) you get leak 0.92 at l=8 and 0.73 at l=32:
entropy nowhere near 1. Fix l and push the ratio to any constant >1 and
entropy still does not approach 1.
6. Beats the incumbent on nothing deployable. The one genuine advantage -
everlasting security against future cryptanalysis including quantum - is
real and is Aumann-Ding-Rabin's, not the proposal's; and against a quantum
-memory adversary the naive XOR-subset gadget is not automatically safe:
Gavinsky, Kempe & de Wolf exhibit an extractor classically secure but
completely insecure against an adversary with comparable quantum storage,
and security had to be re-established by Koenig & Terhal, "The Bounded
Storage Model in the Presence of a Quantum Adversary," IEEE Trans. Inf.
Theory 2008.
If novelty were granted, it would still die twice more:
Killed(inconsistent) on axis 4, and Killed(vacuous)/Killed(rigged) on
axis 5. The recommended live direction is the one the field already moved
to - Dodis, Quach & Wichs, "Speak Much, Remember Little: Cryptography in
the Bounded Storage Model, Revisited," EUROCRYPT 2023, pp. 86-116.
Tooling note: WebFetch could not resolve eprint.iacr.org,
www.wisdom.weizmann.ac.il, or www.research-collection.ethz.ch - outside
the session's allowed network domains, so full texts were not read. All
citations come from search results plus arXiv/Harvard/IACR PDFs surfaced
in those results. Exact theorem statements in Dziembowski-Maurer 2004,
Harnik-Naor 2006 and Dodis-Quach-Wichs 2023 are cited from abstracts and
citing works, not verified against full papers. The prior-art
identification itself is not in doubt.
(end verbatim)

Verdict: Known rediscovery
Autopsy: Taught that the gate works and that the slate's prior-art screen
is trustworthy for this round. Unplanted yield worth keeping, none of
which I predicted: (1) the storage bound is the WRONG bound - an
unbounded-computation adversary stores a compressing function, not raw
bits, which is why extractor proofs were needed; (2) NIST's own randomness
beacon publicly archives every past pulse, nullifying the storage
assumption for any real beacon instantiation; (3) my prediction's
governing parameter was wrong - leak is gamma^l in the per-bit sample
count l, not a function of the volume/storage ratio, so the prediction was
false as written, not merely unoriginal; (4) Dziembowski-Maurer 2004
proves BSM key agreement impossible without a pre-shared key, so the
no-computational-assumption claim was self-refuting; (5) quantum storage
is a separate axis that unbounded computation does not cover.
Relocates to: the streaming BSM variant of Dodis-Quach-Wichs (EUROCRYPT
2023), where the adversary's storage may exceed the honest parties' and
the quadratic-gap barrier does not apply. Also relocates the general
lesson for C-03: "no computational assumption" claims die at the KEY
SETUP step, not in the cipher. Check C-03's custodian authentication and
refresh channel against exactly that failure.

## 2026-12-21 C-00: orchestrator verification of the adversary's central claim
Per /falsify step 8, the adversary's central claim was checked, not taken
on trust.

CONFIRMED. Independent search returns Maurer, "Conditionally-Perfect
Secrecy and a Provably-Secure Randomized Cipher," J. Cryptology 5(1):53-66,
1992, DOI 10.1007/bf00191321, including the satellite-broadcast
instantiation and the short-key/long-plaintext evasion of Shannon's bound.
The primary abstract material also corroborates the adversary's strongest
technical attack in Maurer's own words: the security "was proved only under
the unrealistic assumption that the enemy stores actual randomizer bits in
his memory." That is precisely the adversary's point that an
unbounded-computation adversary stores a compressing function rather than
raw bits. Accepted.

CORRECTION TO THE ADVERSARY (it overstated one point). Its attack 5 claims
the leak probability "depends on l, NOT on the volume/storage ratio". That
is half right. With stored fraction gamma and l sampled positions per pad
bit, p_leak = gamma^l, and gamma = storage/volume = 1/ratio, so the ratio
does enter, through gamma. Computed:
   ratio 1.01 (gamma 0.9901): leak 9.235e-01 (l=8), 7.273e-01 (l=32)
   ratio 2.00 (gamma 0.5000): leak 3.906e-03 (l=8), 2.328e-10 (l=32)
   ratio 10.0 (gamma 0.1000): leak 1.000e-08 (l=8), 1.000e-32 (l=32)
For any fixed l, leak -> 0 as the ratio grows. So the prediction is not
false-as-written for the reason given. The correct kill is the adversary's
other one: the constant is unquantified AND l-dependent, so any failure is
absorbed by raising it. Verdict label unchanged (Known rediscovery; the
prior-art kill is independent of this point), but the reason stands
corrected. Recorded so the correction is not lost: the adversary is not
authoritative either.

## 2026-12-21 C-03: pre-registration
Prediction: (i) assumption audit returns zero computational primitives on
the confidentiality path; (ii) pad consumption n*(L+c) bytes per epoch;
(iii) no pad reuse across shares or epochs.
Kill condition: as card C-03 (a)-(e).
Sealed adversary prediction (from GEN-01): adversary identifies the
share-refresh step as requiring a PRG unless it consumes fresh pad, OR
names Herzberg-Jarecki-Krawczyk-Yung 1995 proactive secret sharing.
Predicted Killed(reduction), ~10% survival.

## 2026-12-21 C-03: orchestrator result (vacuity check, before adversary)
Test: paths/crypto-floor/tests/c03_vacuity.py - exact posterior
enumeration over GF(13), k=3, n=5. No sampling; no data generated by the
claim's own equations. Toggles the mechanism the claim blames (the pad).
Result (verbatim):
  ADVERSARY BELOW THRESHOLD (holds j=2 of N=5, K=3)
    PAD TOGGLED OFF: secrets with nonzero posterior 13 of 13, spread 0.000e+00
    PAD TOGGLED ON : secrets with nonzero posterior 13 of 13, spread 0.000e+00
    VERDICT below threshold: posteriors identical? True
  ADVERSARY AT THRESHOLD (holds j=3 of N=5)
    PAD TOGGLED OFF: 1 of 13, secret recovered exactly: True
    PAD TOGGLED ON (adversary lacks pad values, marginalised): 13 of 13,
      2197 consistent sharings, spread 0.000e+00
Sweeps run: the pad toggle itself (on/off), and adversary share count
j = K-1 versus j = K, which are the two regimes that exist.
Trivial control: threshold sharing alone with no pad at all - and below
the threshold it MATCHES the full construction exactly.
Finding: the pad is INERT below the threshold and the sharing is INERT at
or above it. The two components never both carry load in the same regime,
so the claim's "composition of three unconditional components" describes a
disjunction of two mechanisms covering disjoint regimes, not a composition.
BUG FOUND IN MY OWN TEST, recorded per /falsify step 6: the first run
reported the secret as recovered even with pads on, because the pad values
were passed into the posterior function, modelling an adversary who knows
the key. Fixed by marginalising over unknown pads; the above-threshold
figure changed from 1-of-13 to 13-of-13. The below-threshold inertness
result is unaffected, since pads-off was already exactly uniform.

## 2026-12-21 Adversary report: "empty assumption cut set" cascade claim
Claim reviewed: a hybrid KEM cascade whose minimum assumption cut set is
EMPTY by construction (no hash, entropy source, field arithmetic or
hardness family shared between any two components).
Verdict: Killed(reduction).
Primary kill (structural obstruction, Q2): any combiner emitting a single
shared secret K = W(k_1..k_n, ctxt) places W on every path, so by the
claim's own enumeration rule ("every primitive reachable on more than one
path") the cut set is >= 1 for every such combiner; the "secure if any one
component is secure" theorems of Giacon-Heuer-Poettering, Bindel et al.
(eprint 2018/903), Alagic-Bajaj-Kocoglu (eprint 2025/1444) and X-Wing all
take W's split-key-PRF/dual-PRF security as an explicit premise, not a
consequence. Dropping W (true AEAD cascade) removes the shared hash but
also removes the theorem: Maurer-Massey, "Cascade Ciphers: The Importance
of Being First", J. Cryptology 6:55-61 (1993), guarantees only "at least
as strong as the FIRST component"; "as strong as the strongest" needs
commuting ciphers, and Gazi-Maurer (Asiacrypt 2009) show the stronger
guarantee fails under the most general attack model. Both horns give
cut set >= 1 or no any-one-secure premise.
Secondary: Panther (eprint 2026/781) does NOT achieve or target cut-set
zero - it pairs FrodoKEM with ML-KEM, i.e. two LWE-lineage, Keccak-using
components. Suspect cleared, claim unsaved.
Caveat recorded: eprint.iacr.org and arxiv.org do not resolve from this
session. All paper content above is from search-result snippets and
abstracts, NOT full text. Proof details unverified.

## 2026-12-21 C-03: adversary verdict (adversarial reviewer subagent)
Adversary report (verbatim):
Verdict: Killed(inconsistent). As written the spec contradicts itself three
ways: item 2 says pad material is "generated once and transported offline";
item 4 requires "fresh raw pad material" every epoch; item 5 forbids any PRG
that could stretch the once-generated material. Pick any two, the third
fails. Repaired (drop the redundant per-custodian pad layer, keep raw pad
only for the resharing channels) the construction is exactly LINCOS, Braun,
Buchmann, Demirel, Fujiwara, Geihs, Moriai, Sasaki, Waseda, ASIACCS 2017,
DOI 10.1145/3052973.3053043, implemented on the Tokyo QKD Network — proactive
secret sharing with one-time-pad/QKD information-theoretically private
channels for long-term archival confidentiality. In repaired form the verdict
would be Known rediscovery, not Survived.
Second independent kill (verified by exhaustive enumeration, not the author's
script): the custody of the pad is unspecified, and under the only reading
consistent with the spec's own threat model (pad co-located with its share, so
compromising a custodian yields both) the pad is inert in EVERY regime, not
only below threshold — at j=k the posterior collapses to the true secret with
probability 1 even with pads present. Under the other reading the pad holder is
a k=1 single point of total compromise, or the pads must themselves be shared,
which regresses. Author's attack (a) understated this.
Third: proactive refresh is void against the mobile adversary it names,
because pre-positioned pads mean one compromise of one custodian at any time
yields that custodian's pad for all future epochs.
Prior art verified by web search only; eprint.iacr.org, arxiv.org and every
other host failed DNS resolution in this session, so no primary text was read
directly. All citations are secondary-sourced.
Autopsy (what it taught, where it relocates): the live question is not "can
confidentiality be assumption-free" (yes, since 1949 and since Shamir 1979)
but "can the pad corpus a long-horizon IT scheme consumes be made smaller
than the secret it protects". C-03 answers no: it spends n^2*L per epoch to
protect L. Relocates to the key-budget axis, which is C-02's territory.

## 2026-12-21 C-01: pre-registration (recorded late, flagged as such)
NOTE ON ORDER: the entry above this one was appended by the adversary
subagent itself, not by me. Integrity checked: 26 insertions, 0 deletions,
no earlier entry altered. Per CLAUDE.md the verbatim record is my job, so
it follows below. The subagent's own summary is left standing; it is not
edited or removed.
Prediction: cut-set size = 0 for the proposed cascade; >= 1 for
X25519+ML-KEM-768 as deployed; >= 1 for any ML-KEM+HQC pairing.
Kill condition: as card C-01 (a)-(d).
Sealed adversary prediction (from GEN-01): adversary finds that Panther
(eprint 2026/781) already targets this, OR that cut-set zero is
unachievable because the combiner needs one shared KDF to bind components.
Predicted Killed(reduction) or Known rediscovery, ~15% survival.
SEALED PREDICTION OUTCOME: matched on the SECOND disjunct and refuted on
the first. Cut-set zero is unachievable for the stated reason. Panther was
cleared, not confirmed - it pairs two LWE-lineage Keccak-using components
and does not target cut-set zero at all. My suspect was wrong; my
structural worry was right.

## 2026-12-21 C-01: adversary verdict
Adversary report (verbatim):
VERDICT: Killed(reduction)
Access caveat, stated up front: eprint.iacr.org and arxiv.org do not
resolve from this session (getaddrinfo ENOTFOUND on every direct fetch).
Everything below rests on WebSearch result snippets, abstracts and
third-party summaries - no full text was read, no proof was verified.
Where a point depends on a proof's interior I say so. The diagnosis papers
you cite do exist and are correctly titled; I confirmed metadata, not
contents.
Strongest kill: cut-set zero is structurally unreachable for any
construction that has the theorem you want. The claim is self-defeating
under its own counting rule. Your OBSERVABLE is "enumerate every primitive
reachable on more than one path (hash, PRF, XOF, RNG, field/ring,
reduction target)." Every combiner in the literature emits a single shared
secret as K = W(k_1,...,k_n, context) and W is on every path by
construction. Break W and the hybrid dies regardless of component
security. So cut set >= 1, necessarily, for any single-secret combiner -
and the shared primitive is the one doing all the binding work.
This is not a modelling artifact; it is the explicit premise of every
combiner theorem:
- X-Wing (Connolly-Schwabe-Westerbaan, CiC Vol 1 No 1;
  draft-connolly-cfrg-xwing-kem-11) is IND-CCA "if ML-KEM-768 is IND-CCA
  and SHA3-256 is secure as a PRF." The hash is a conjunct, not a
  corollary.
- draft-ietf-lamps-pq-composite-kem-06 states the combiner KDF must be a
  dual-PRF - collision- and second-preimage-resistant on each input
  independently - and that "SHA3 is known to have all of the necessary
  dual-PRF properties [X-Wing]."
- Giacon-Heuer-Poettering compute k = PRF(dPRF(k_1,k_2), c_1||c_2);
  Alagic-Bajaj-Kocoglu, "The Best of Both KEMs" (eprint 2025/1444)
  instantiate W as a split-key PRF; Bindel et al. (eprint 2018/903)
  likewise. In all of them W's security is assumed.
- eprint 2026/140, "On the Necessity of Public Contexts in Hybrid KEMs: A
  Case Study of X-Wing" (Kang/Lee/Son, approved 2026-01-29) tightens this:
  under X-Wing's deployed raw-output interface distinct classical
  ciphertexts can yield the same shared secret, which is precisely why the
  classical ciphertext must be hashed in the outer KDF. The shared hash is
  load-bearing for correctness of the binding, not decoration you can
  disaggregate.
You cannot exempt your own combiner's KDF from the count, because your own
PREDICTION doesn't: you score X25519+ML-KEM at >=1 citing "Keccak/SHAKE
shared between ML-KEM and the KDF." The KDF is a path in your enumeration.
Apply the rule symmetrically and your cascade scores >=1 too. Exempting it
is Killed(rigged); counting it is Killed(reduction).
The only escape closes the other jaw. Drop the combiner entirely - a true
cascade, AEAD_1(AEAD_2(m)), each layer with its own hash and its own key.
Now no shared KDF. But you have also thrown away the theorem you are
trying to preserve: Maurer & Massey, "Cascade Ciphers: The Importance of
Being First," J. Cryptology 6:55-61 (1993) - a cascade is at least as hard
to break as its FIRST component. "At least as hard as the most difficult
component" holds only if the ciphers commute. Gazi & Maurer (Asiacrypt
2009) sharpen this: the "strongest component" guarantee of
Bellare-Rogaway and Damgard-Knudsen holds only against attacks limited to
full blocks; under the most general attack model the cascade is only as
strong as its first cipher.
So: shared combiner -> cut set >= 1. No combiner -> no "secure if any one
component is secure." The mechanism needs both at once and cannot have
them. That is the structural obstruction you asked me to find.
Remaining attacks, in brief:
1. Panther does not achieve or target cut-set zero - but that doesn't save
you. Per the eprint 2026/781 record (Palaniswamy, Palmieri, Das; received
2026-04-20, 3 revisions to 2026-06-22), Panther is six robust combiners
pairing FrodoKEM with ML-KEM - two components from the same LWE lineage,
both Keccak-dependent. Panther-SS "interleaves the constituent ciphertexts
and binds the cut-positions via a structural tag" - a binding tag is
another all-paths primitive. Panther's cut set is at least {Keccak, LWE};
on your axis it is worse than X-Wing. Verdict here is not "known
rediscovery." Your suspect is cleared; the claim dies on its own
obstruction instead. (Full text unread.)
2. The metric is granularity-relative, so "read off the specification" is
false. The third-party review of 2026/3352 stresses these are "conditional
limits on proof coverage at the paper's chosen granularity, not attacks on
the primitives." Cut-set size is a function of the analyst's atom choice:
coarsen atoms to "sponge/symmetric primitive" and nothing can ever be
disjoint; refine to "SHA3-256-as-PRF vs SHAKE256-as-XOF with distinct
domain separation" and even X-Wing's sharing partly dissolves. Your
prediction of "0" is therefore manufacturable by refining atoms and your
">=1" by coarsening them. Unswept analyst choice on the sole observable -
the prediction is not falsifiable as stated until the atom granularity is
fixed in advance and justified independently of the answer you want.
3. Your enumeration is strictly narrower than the metric you cite, so zero
on yours != zero on theirs. 2026/3352's atoms "name failures of
assumptions, implementations or operational conditions," with a refinement
order and an algorithm with correctness proof. Your enumeration covers
spec primitives only. You are driving a sub-metric to zero and reporting
it as the cut set of the cited framework. Worse, arXiv 2611.39984, which
you cite as support, makes the opposite point its headline: a single
compromised server or human error hits both layers, and the combination's
gain is bounded by a correlation parameter. Shared implementation, shared
OS, shared process address space, shared designer, shared proof technique
and shared side channel all survive cut-set zero untouched. A cascade of
two decapsulations in one process is more side-channel surface, not less.
4. "Hardness family from a different lineage" is a judgement call, and the
lineages are demonstrably entangled. There are known quantum-algorithmic
frames spanning your "disjoint" families: Regev's quantum reduction
LWE -> Dihedral Coset Problem, with EDCP proven equivalent to LWE; a
hardness reduction from uSVP to HSP on Z^k; HIDDEN SHIFT reduces to HIDDEN
SUBGROUP in polynomial time for arbitrary groups (the frame that covers
CSIDH via Kuperberg). Most damaging: arXiv 2610.36731, "Beyond LWE:
Post-Quantum Assumptions under a Counterfactual Break of the Dihedral
Coset Problem" exists precisely to ask which assumptions fall together
under one DCP break - and a snippet from that literature states that "the
noisy dihedral problem of Theorem 8.1 is LPN, so that formulation gives no
separate hardness." That places a code-lineage assumption inside the same
dihedral frame as lattices. Your six-item enumeration contains "reduction
target" but no atom for shared quantum algorithmic frame, so a DCP break -
the canonical cross-lineage common cause - is invisible to your count.
5. It is not deployable, and the missing pieces are not engineering gaps
but absent primitives. As of now the standardized KEM set is ML-KEM alone;
HQC was selected as the non-lattice backup (planned FIPS 207) but sources
report no draft published as of 10 Dec 2026. There is no standardized
isogeny KEM (SIKE advanced to round 4 and was broken) and no hash-based
KEM at all - SLH-DSA is a signature scheme. So lineage #3 and #4 must be
non-standard, unreviewed, or broken. Meanwhile Classic McEliece carries a
~261 KB public key and HQC-128 a ~4.4 KB ciphertext against ML-KEM-768's
1088 B. And adding a weak component is not free under the cascade
semantics of kill #1: Maurer-Massey gives you the FIRST component, not the
best one, so ordering a shaky disjoint-lineage component first can make
the cascade weaker than the hybrid it replaces.
6. The trivial control already exists and is already standardized.
draft-ietf-lamps-pq-composite-kem-06 already specifies that "all
SHA2-based constructions MUST use SHA2 within an HMAC construction such as
HKDF-SHA2." So "use SHA-2 in the KDF instead of SHA-3" is not a thought
experiment - it is a shipped option that removes the exact Keccak path
your own prediction names, at a one-line cost. That control captures the
entire measurable delta for the deployed hybrid. Relatedly, eprint
2026/1754, "SoK: Why Optimal Cryptographic Combiners Do Not Get Deployed"
reports that provably optimal XtM was in zero production libraries as of
March 2025 while weaker HKDF ships in 91% of 44 libraries - the empirical
base rate for "provably better combiner, therefore deployed" is
approximately zero.
What survives: only the diagnosis, which you already concede is not yours
(2026/3352, 2026/3320, arXiv 2611.39984), plus one genuinely clean
negative result worth keeping: Panther (2026/781) pairs two LWE-lineage,
Keccak-dependent components and so does not reduce the cut set at all - a
correct and publishable observation about a 2026 paper that advertises
robustness. That is an audit finding, not a construction.
(end verbatim)

## 2026-12-21 C-01: orchestrator verification
Per /falsify step 8, the central claim was checked rather than accepted.
CONFIRMED on both horns.
(1) The combiner horn is sound by inspection: any combiner emitting ONE
shared secret computes it as a function of every component output, so that
function is reachable on every path and the claim's own enumeration rule
counts it. The claim cannot exempt its own KDF while scoring the deployed
hybrid's KDF as a shared path. That asymmetry is the kill, and it is mine
to own: I wrote the rule and then applied it to myself more leniently than
to the incumbent.
(2) The cascade horn is confirmed by independent search. Maurer & Massey,
J. Cryptology 6(1):55-61 (1993), DOI 10.1007/BF02620231: proved "for very
general notions of breaking a cipher and of problem difficulty, that a
cascade is at least as difficult to break as the first component cipher",
dependent on component keys being chosen independently; and only "if the
ciphers commute, a cascade is at least as difficult to break as the
most-difficult-to-break component cipher". So dropping the combiner really
does cost the any-one-secure guarantee unless the components commute,
which disjoint-lineage KEMs do not. Accepted.
Verdict: Killed(reduction)
Autopsy: Taught that a robustness theorem's premises are not free - the
binding function IS a shared assumption, and a metric that counts shared
primitives must count the thing doing the binding. My construction wanted
the combiner's guarantee and the cascade's disjointness at once; those are
exclusive. Unplanted yield worth keeping: (a) the cut-set metric is
granularity-relative, so any target value is manufacturable by choosing
atoms, which makes my sole observable unfalsifiable until granularity is
fixed in advance - this is an unswept analyst choice and it is the same
failure /falsify step 5 warns about; (b) the "disjoint lineage" premise is
empirically false, with LWE and a code assumption sharing the dihedral
frame (arXiv 2610.36731); (c) the standardized KEM set is ML-KEM alone,
with HQC's FIPS 207 draft unpublished, so a 3+-lineage cascade has nothing
reviewed to be built from; (d) eprint 2026/1754 reports provably optimal
combiners ship in zero of 44 libraries while weaker HKDF ships in 91%, so
the deployment premise behind the whole claim is near-zero.
Relocates to: the one defensible residue is an AUDIT, not a construction -
Panther (2026/781) advertises robustness while pairing two LWE-lineage,
Keccak-dependent components, so its cut set is at least {Keccak, LWE}.
That is checkable against the paper and is the only thing here worth
pursuing. It requires reading the full text, which this session cannot
reach: eprint.iacr.org and arxiv.org do not resolve from this environment.
Blocked on network access, and recorded as blocked rather than guessed.

## 2026-12-21 C-03: adversary verdict
NOTE: the adversary subagent again appended its own entry above. Integrity
checked: 0 deletions, no earlier entry altered. Verbatim record follows,
per CLAUDE.md.

Adversary report (verbatim, abridged only in table formatting):
VERDICT: Killed(inconsistent). Repaired, it becomes Known rediscovery of
LINCOS. Either way it does not survive.
Fetch caveat up front: every WebFetch in this session failed DNS
resolution - eprint.iacr.org, arxiv.org, static.aminer.org,
archive.cps-vo.org, download.hrz.tu-darmstadt.de,
jis-eurasipjournals.springeropen.com. I read no primary text directly. All
citations below are from WebSearch result snippets, i.e. secondary-sourced.
THE SINGLE STRONGEST KILL: the spec contradicts itself three ways and
cannot be instantiated as written.
- Item 2: pad material is "generated once and transported offline."
- Item 4: refresh uses "fresh raw pad material" every epoch, for 10^5
  epochs.
- Item 5: no PRG, PRF, XOF or KDF may stretch material - "if one is
  required to make the scheme work, the claim is dead."
Pick any two and the third fails. Pads generated once cannot be fresh for
10^5 epochs unless they are stretched (forbidden) or re-couriered every
epoch (contradicting "generated once"). This is kill condition (a) landing
by the spec's own stated rule, with no literature needed.
Worse, the "generated once" horn also voids item 4's security claim
independently: pre-positioned pads defeat the mobile adversary that
proactive refresh exists to stop. If custodian i holds, today, the pad it
will use in epoch 40,000, then a single compromise of custodian i at any
time in 100,000 years yields its refresh material for all future epochs.
Proactive security's whole premise - Ostrovsky & Yung, "How to withstand
mobile virus attacks," PODC 1991, pp. 51-61; Herzberg, Jarecki, Krawczyk,
Yung, "Proactive Secret Sharing Or: How to Cope With Perpetual Leakage,"
CRYPTO '95, LNCS 963 - is that epoch-i knowledge is useless in epoch j.
Pre-positioning destroys exactly that.
AND THE REPAIRED VERSION IS ALREADY PUBLISHED, AND ALREADY BUILT. Drop the
redundant per-custodian pad layer, keep raw pad/QKD material only for the
resharing channels, and you have, component for component: LINCOS: A
Storage System Providing Long-Term Integrity, Authenticity, and
Confidentiality - Braun, Buchmann, Demirel, Fujiwara, Geihs, Moriai,
Sasaki, Waseda. ASIACCS 2017, DOI 10.1145/3052973.3053043; ePrint
2016/742. Shamir sharing + proactive secret sharing for long-term archival
confidentiality, with one-time-pad encryption over quantum key
distribution providing the information-theoretically private channels
inside the PSS protocol - the exact component your attack (b) correctly
identified as necessary. It was implemented on the Tokyo QKD Network.
Follow-ons close every remaining gap: ELSA (Geihs & Buchmann, ICISC 2018;
full version EURASIP J. Inf. Security 2020, DOI
10.1186/s13635-020-00108-9); MULTISS (Prevost, Alibart, Marin, Kaplan,
2024, ePrint 2024/1915); and POTSHARDS: Secure Long-Term Archival Storage
Without Encryption (Storer, Greenan, Miller, USENIX ATC 2007; ACM Trans.
Storage 2009), the ancestor, stating the motivation verbatim: "it is very
difficult to manage keys and update cryptosystems to provide secrecy
through encryption over periods of decades... secret splitting does not
require the same updating as encryption, which is only computationally
secure."
Novel parts: zero. Not the sharing (Shamir 1979), not the pad (Shannon
1949/Vernam), not Wegman-Carter (1981), not proactive refresh (1991/1995),
not the archival application (POTSHARDS 2007), not the OTP-for-PSS-channels
trick (LINCOS 2017), not the no-computational-primitive design rule - that
rule IS the defining premise of this literature. The one thing C-03 does
that the published systems don't is claim more than they do, and that
extra claim is false.
2. THE COMPUTATIONAL PRIMITIVE THAT CANNOT BE REMOVED. Not the entropy
source, not the field arithmetic. It is the commitment inside the
refresh's verifiable secret sharing, and it is unremovable by an
impossibility theorem, not by engineering. Proactive refresh against
anything but a passive adversary requires VSS so honest custodians can
reject malformed sub-shares. A commitment cannot be simultaneously
unconditionally hiding and unconditionally binding (Lo-Chau 1997, Mayers
1997). So: unconditionally hiding (what confidentiality demands) implies
computationally binding only - ELSA says this outright, "statistical
hiding security" - and an unbounded adversary breaks binding, equivocates
on sub-shares during refresh, and renders the archive unreconstructable.
Confidentiality survives; the archive does not. Unconditionally binding
implies computationally hiding implies confidentiality dies. Escape via
honest-majority + broadcast (Nojoumian's PSS assumes t < n/4) changes the
threat model from "fewer than k of n" to a corruption bound, i.e. a
different claim. The published systems are honest about this residual.
C-03's "NO computational assumption anywhere" is strictly stronger than
what LINCOS/ELSA claim, and the impossibility theorem says LINCOS/ELSA are
right and C-03 is wrong.
Other candidates judged honestly: entropy source as PRG survives as a
practical, not structural, objection - NIST SP 800-90B makes conditioning
optional and permits non-vetted conditioners, but every vetted
conditioning component is cryptographic (HMAC, AES-CMAC, approved hashes,
Ascon), so any certified full-entropy product silently reintroduces the
forbidden primitive. Removable in theory, present in every validated
implementation. Field arithmetic: clean, not a kill. Share addressing: a
100,000-year index synchronisation problem, where one desync between a
share and its pad offset is pad reuse, kill condition (e), self-inflicted.
Custodian authentication across epochs: a key authenticates a key-holder,
not an institution; across 10^5 years every custodian organisation turns
over ~10^3-10^4 times and the spec has no succession mechanism, and
succession is itself a full transfer of secret-bearing material.
3. THE 100,000-YEAR KEY BUDGET - YOUR ATTACK (b) IS WRONG, AND SO IS KILL
CONDITION (c). The budget is NOT the binding constraint. Per epoch, with
pads for confidentiality (n*L), IT-private pairwise channels for the
zero-sharing sub-shares (n(n-1)*L) and WC keys (n*32 B), the dominant term
is n^2*L:
  L=1 TB, n=5, 1 yr epoch, 10^5 epochs: 25 TB/epoch, 2.5 EB total,
    2.5e6 x archive, 790 kB/s (6.3 Mbit/s) sustained
  L=1 TB, n=5, 10 yr epoch, 10^4 epochs: 250 PB total, 79 kB/s
  L=1 GB, n=5, 1 yr epoch: 2.5 PB total, 790 B/s
  L=1 MB, n=3, 1 yr epoch: 900 GB total, 0.29 B/s
  L=1 MB, n=3, 100 yr epoch, 10^3 epochs: 9 GB total, 0.003 B/s
2.5 EB sounds fatal and isn't. Amortised it is 25 TB/year - roughly one
tape cartridge per year, and 6.3 Mbit/s of true entropy, which commercial
QRNGs exceed by two to three orders of magnitude. Generation and transport
volume are feasible. I had expected this to be the kill and it is not; (c)
does not fire, and your stated belief that "the 100,000-year key budget is
the binding constraint" does not hold.
What IS fatal is structural, and scale-free, so it holds even for the 1 MB
case: pre-positioned, the pad corpus is itself a 2.5 EB (or 9 GB) secret
that must stay secret and unaltered for up to 100,000 years. The scheme
reduces "keep 1 TB secret for 100 ky" to "keep 2.5 EB secret for 100 ky" -
a strictly larger instance of the problem it was built to solve. That is a
reduction to a harder problem, not a solution. Or couriered per epoch:
10^5 consecutive successful courier operations, never once missed or
intercepted, plus 3.3e3 full migrations of the pad corpus across media
generations (~30-year rated life). The binding constraint is institutional
continuity, not bandwidth - and no institution in recorded history has
lasted 1% of the horizon.
4. WHAT THE THREAT MODEL QUIETLY EXCLUDES. All four of your candidates
fire, and a fifth: (1) accumulated collusion - with pre-positioned pads an
adversary taking one custodian per epoch accumulates everything; (2)
availability wholly absent - WC authentication detects corruption, it does
not prevent it; any n-k+1 custodians erasing shares destroys the archive,
and over 100,000 years that is the expected outcome, not the tail. The
spec has no repair protocol, where POTSHARDS built secure distributed RAID
precisely because availability is the dominant archival risk; (3) traffic
analysis - Shamir is length-preserving and the spec adds no padding, so
share size reveals L exactly, and for an archive the metadata often is the
secret; (4) insider rotation - no succession mechanism; (5) verified pad
destruction - security requires every custodian to securely erase every
consumed pad byte forever, an assumption strictly stronger than "fewer
than k are compromised" and nowhere in the spec. One custodian that
archives its spent pads retroactively breaks every epoch it participated
in.
5. DOES WEGMAN-CARTER STAY INFORMATION-THEORETIC? Mostly yes; three
cracks. "One-time key per share per epoch" is the wrong granularity - it
is one key per epoch, not per message, and any epoch with more than one
authenticated object reuses a polynomial-hash key; polynomial hashing is
brittle under reuse, "the security of MAC algorithms based on universal
hash functions collapses once a few forgeries are found; sometimes even a
single forgery suffices" (Handschuh & Preneel, CRYPTO 2008). Epsilon is
unquantified - forgery probability is approx (#blocks)/|F|; at L=1 TB that
is 6.25e10 blocks, so a 128-bit field gives approx 2^-91 (fine) and a
64-bit field gives approx 2^-23 (not fine), and the spec does not say
which. No replay or rollback protection without an epoch counter.
6. DOES IT BEAT AES-256-GCM? Yes on one axis - immunity to future
cryptanalysis of the symmetric primitive - but the incumbent was chosen
wrongly. The pads are not what wins it: plain k-of-n Shamir sharing with
no pads at all wins that axis at zero pad cost, which is POTSHARDS 2007.
The right strongest incumbent was never AES-256-GCM; it was
POTSHARDS/LINCOS. Against that incumbent C-03 is strictly dominated:
identical information-theoretic confidentiality, plus n*L wasted pad bytes
per epoch. Nominating AES-256-GCM - an incumbent that loses the assumption
axis by construction - is an incumbent selection that flatters the scheme.
That is kill condition (d)-adjacent and borderline Killed(rigged).
REMAINING ATTACKS: (A) Your attack (a) is understated - the pad is inert
in EVERY regime, not just below threshold. The spec never says who holds
the pad. Enumerated exhaustively over every subset (P=13, k=3, n=5), both
custody models. Model (i), pad stored with its share (the natural reading,
and the only one consistent with the spec's own threat model of custodian
compromise): posterior uniform for all |subset| <= 2, and at j = k the
posterior collapses to the true secret with probability 1 even with pads
present. The pad changes the adversary's knowledge by exactly zero at
every single subset size. Not "two components that never both carry load"
- one component and one no-op. Model (ii), pads held off-site: the pad
does extend protection past k, but then the pad-holder is a k=1 single
point of total compromise, strictly worse than the threshold it was meant
to reinforce. Share the pads to fix that and you have an infinite regress
of pads-for-pads. Neither horn yields a composition, and the spec picks
neither. (B) Your attack (b) is right about the mechanism, wrong about the
consequence. (C) Shamir below threshold already outputs uniform shares, so
additively masking a uniform value with a uniform pad is provably a no-op.
(D) Minor, unresolved: byte-string to prime-field encoding unspecified;
field size unspecified; no treatment of share/pad index synchronisation.
WHERE IT RELOCATES: the live question is not "can confidentiality be
assumption-free" - settled affirmatively in 1949 and again in 1979, and
the archival application in 2007. It is "can the pad corpus a long-horizon
IT scheme consumes be made smaller than the secret it protects?" C-03
answers no: it spends n^2*L per epoch to protect L, and converts the
problem into a larger copy of itself. Note for C-02: the arithmetic above
shows raw volume is NOT the obstacle, so a C-02 that argues from courier
bandwidth will be vacuous the same way (c) was.
(end verbatim)

## 2026-12-21 C-03: orchestrator verification
Three load-bearing claims checked.
(1) SPEC SELF-CONTRADICTION: CONFIRMED by inspection of my own card, no
external source needed. Card item 2 says pad material is "generated once
and transported offline"; item 4 says refresh uses "fresh raw pad
material" each epoch; item 5 forbids any PRG/PRF/XOF/KDF. The three cannot
hold together. I wrote all three and did not notice. This is the whole
kill and it was available to me before any adversary ran.
(2) LINCOS: CONFIRMED by independent search. Braun, Buchmann, Demirel,
Geihs, Fujiwara, Moriai, Sasaki, Waseda, "LINCOS: A Storage System
Providing Long-Term Integrity, Authenticity, and Confidentiality,"
ASIACCS 2017, pp. 461-468. Abstract material independently retrieved:
"LINCOS uses proactive secret sharing for confidential storage of secret
data" and "a special feature of our LINCOS implementation is the use of
quantum key distribution and one-time pad encryption for
information-theoretic private channels within the proactive secret sharing
protocol. The technological platform for this is the Tokyo QKD Network."
That is precisely the mechanism my attack (b) derived as necessary,
published and implemented in 2017. Accepted.
(3) CUSTODY MODEL - A CORRECTION TO MY OWN TEST, NOT THE ADVERSARY'S.
Re-ran the enumeration over every subset under both custody readings
(scratchpad/custody.py). Result:
  Model (i), custodian holds both its share and its own pad:
    j=1 worst subset (0,)    : uniform, 13 of 13
    j=2 worst subset (0,1)   : uniform, 13 of 13
    j=3 worst subset (0,1,2) : LEAK, 1 of 13, posterior {7: 1.0}
  Model (ii), pads off-site:
    j=1,2,3 : uniform, 13 of 13 at every size
CONFIRMED. My earlier ledger entry said "above threshold the pad is the
ONLY thing protecting the secret." That is TRUE ONLY under model (ii),
which my card never specified and which the card's own threat model
(custodian compromise) contradicts. Under the natural reading the pad is a
no-op at every subset size, exactly as the adversary states. My vacuity
test silently hardcoded the favourable custody assumption - the precise
failure /falsify step 6 warns about, committed by me in the act of running
a check for it. Correction recorded below the original entry, which stands
unedited per CLAUDE.md.
Verdict: Killed(inconsistent); repaired, Known rediscovery of LINCOS 2017.
Sealed prediction outcome: PARTIALLY matched. I predicted death at the
refresh step or by reduction to Herzberg et al. 1995, at ~10% survival.
The refresh step did kill it, but by pre-positioning and by the
hiding/binding impossibility, not by needing a PRG; and the reduction is
to LINCOS 2017, a system I did not know existed, not to the 1995 primitive
I named.
Autopsy: Taught that the no-computational-assumption claim dies at the
VERIFIABILITY step. A commitment cannot be both unconditionally hiding and
unconditionally binding, so proactive refresh against an active adversary
must put a computational assumption somewhere; the honest published
systems concede this and C-03 did not. Unplanted yield worth keeping:
(a) my key-budget attack was WRONG - 2.5 EB amortises to one tape
cartridge a year and 6.3 Mbit/s of entropy, which commercial QRNGs exceed
by orders of magnitude, so volume is not the constraint; (b) the real
constraint is that pre-positioned pads make the scheme a reduction to a
LARGER instance of its own problem - protect 1 TB by keeping 2.5 EB secret
for the same horizon; (c) institutional continuity over 10^5 years, with
~10^3-10^4 custodian successions and no succession mechanism, is the
binding term and it is not cryptographic at all; (d) I chose the wrong
incumbent - AES-256-GCM loses the assumption axis by construction, and the
honest incumbent was POTSHARDS/LINCOS, against which C-03 is strictly
dominated. Choosing a flattering incumbent is the exact failure /falsify
step 7 names, and I committed it.
Relocates to: the only live question left on this path is whether the pad
corpus an information-theoretic long-horizon scheme consumes can be made
SMALLER than the secret it protects. Everything else here is settled
literature. Note carried to C-02: raw volume is not the obstacle, so a
cost argument resting on courier bandwidth is already known to be vacuous.
