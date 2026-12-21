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

## 2026-12-21 C-02: adversary verdict
Adversary report (verbatim, abridged only in table formatting):
VERDICT: Killed(inconsistent). Backed by three further
independently-sufficient kills (vacuous, rigged, and a partial
known-rediscovery). I found no reading under which the claim survives as
stated.
STRONGEST KILL - the mechanism is the wrong quantity: migration does not
protect confidentiality. The claim's entire crossover comes from one term:
(expected number of forced migrations) x (cost per migration). That term is
not a defence of confidentiality at all, and the long-term-security
literature says so explicitly. Geihs & Buchmann, ELSA: Efficient Long-Term
Secure Storage of Large Datasets, ICISC'18 / arXiv:1810.11888, section 1
(verbatim): "In contrast to integrity protection, confidentiality
protection cannot be prolonged. There is no protection against an
adversary that stores ciphertexts today, waits until the encryption is
weakened, and then breaks the encryption and obtains the plaintexts. Thus,
if long-term confidentiality protection is required, then strong
confidentiality protection must be applied from the start."
Re-encrypting an archive under a new algorithm does nothing about
ciphertext the adversary already copied. So the computational scheme's
100k-year cost is NOT a migration series, and the claim's mechanism is
incoherent. It forks, and dies on both branches:
- Branch A - the ciphertext is exposed at some point
  (harvest-now-decrypt-later). Then migrations buy ~nothing, so their cost
  is not what distinguishes the schemes. The real distinguisher is a
  security property, not a cost. That is a qualitative claim already
  published - Braun, Buchmann, Mullan & Wiesmaier, Long Term
  Confidentiality: a Survey, Designs, Codes and Cryptography 71 (2014),
  ePrint 2012/449: "encryption under a computationally secure cryptosystem
  cannot provide a guarantee of long term confidentiality... Long term
  confidentiality is ensured by information theoretically secure ciphers,
  but at the expense of impractical key agreement and key management."
  Dressing a 2014 qualitative result as a 2026 cost crossover adds nothing.
- Branch B - the archive is offline and never exfiltrated (which the
  claim's own "offline key transport" framing implies). Then there is no
  adversary holding ciphertext, no forced migration, and the expected
  migration count is ~0. The trivial control in your item 6 wins outright
  and the crossover V does not exist.
The claim needs migration cost to be large AND migration to be a genuine
remedy. It cannot have both.
2. Item 1 (your predicted kill) - confirmed, and it is quantitative, not
rhetorical. The crossover is a function of the discount rate and nothing
else at leading order. Present-value weight of a constant annual cost
stream over the stated horizon:
  r=0.01%/yr: 99% of PV cost accrued by year 46,007; 1,840 migrations
  r=0.1%/yr : by year 4,605; 184 migrations
  r=1%/yr   : by year 461; 18 migrations
  r=3%/yr   : by year 154; 6 migrations
  r=7%/yr   : by year 66; 2.6 migrations
At r=1% the effective horizon is 461 years, not 100,000 - the last 99.5%
of the horizon contributes under 1% of the cost, and the nominal ~4,000
migrations collapse to ~18. At r=0 the migration integral diverges
linearly, so the pad wins at every volume with any positive per-migration
cost - but then so would any scheme with zero recurring cost, and the
result is a statement about arithmetic, not cryptography. So V is set
almost entirely by an unknowable economic parameter, and the
"100,000-year" framing does no work at any r a defender would actually
use. The observable as specified cannot discriminate.
Institutional-survival term is worse and runs AGAINST the pad: longest
continuously-operating firm on record (Kongo Gumi, ~578-2006) failed at
~1,400 years. The computational archive tolerates custodial discontinuity
- the bytes stay secret while nobody touches them. The pad archive does
not: lose the pad and the data is gone, leak it once in 100,000 years and
the data is public. The pad requires unbroken custodial secrecy across the
horizon; that is a far heavier institutional assumption than the one it
claims to remove.
3. Item 5 (rigged accounting) - confirmed twice over, and the correction
reverses the sign. (a) Migration rides free on media refresh, which both
schemes already pay. LTO tape is re-written roughly every 5 years and
rated ~30; BD-R 50-100 years; M-DISC's 1,000-year figure is vendor-stated
and described in the preservation literature as "clearly only
theoretical." So 100k years means ~3,300-20,000 refresh cycles for either
scheme. Crypto deprecation cadence from the claim's own record is ~1 per
25-30 years per archive - slower than the refresh cadence. Every crypto
migration therefore folds into a copy already budgeted. Marginal cost of
re-encrypting during that copy (AES-NI at 5 GB/s/core, 100 W, $0.10/kWh,
vs LTO-8 at $79/30 TB): 0.021% of the media cost, at every volume - $0.56
of CPU against $2,633 of media per petabyte. "Cost per migration" is not an
independent term. (b) The migration dollar figures in the literature are
for the wrong object: $100K-$500K inventory, $500K-$2M tooling, $1M-$5M
agility development, the $21.4M Australian NPP CAPEX peak, ~$255/asset SEC
estimate and the $387bn-by-2035 projection are all live, heterogeneous,
interoperating estates. A cold single-custodian archive has none of that.
Importing those numbers is a category error that manufactures the
crossover. (c) The pad is charged nothing for the costs that actually
dominate it. Steady-state stored bytes: computational = V; OTP+WC = V
(ciphertext) + V (pad at the other site) + tags >= 2V - and both copies pay
the full media-refresh series. Under fair accounting the pad's cost is
strictly greater at every volume and no crossover exists.
4. Item 2 - the migration-frequency term is load-bearing, and the sample
is not small, it is EMPTY. Sort the five cited deprecations by failure
mode: DES died of 56-bit key length and 3DES of 64-bit block size
(Sweet32) - both parameter limits known at design time, not surprise
cryptanalysis. MD5 and SHA-1 died of collision resistance - a property
archival confidentiality does not use. RSA-1024 died of key length against
GNFS. NIST IR 8547 (final, Oct 2026 - confirmed: deprecate
quantum-vulnerable public-key after 2030, disallow after 2035) is a policy
compliance date for interoperating systems, not a prediction of
cryptanalytic break. Of six cited events, ZERO are "the confidentiality of
a wide-margin symmetric cipher fell by surprise" - which is the event the
estimator must predict. The base rate is 0 out of 0. The estimator is
built from a different event class than the one it forecasts; its variance
doesn't merely swamp the crossover, it is undefined.
5. Item 3 - yes, and the empirical record inverts the claim's own evidence
base. The pad has a WORSE observed failure record than AES-256. AES-256
confidentiality: never broken. One-time pad confidentiality: broken in
practice, with real plaintext recovered. VENONA - the Soviet manufacturer
produced ~35,000 pages of duplicate key under wartime pressure in 1942;
Hallock and Feinstein found the depths; traffic was read through 1945,
with decrypts withheld until 1995 (NSA, VENONA: An Overview). If you score
schemes by observed historical failure - which is exactly the claim's
chosen method - the pad loses. The pad's security does not rest on "no
assumptions"; it rests on "no operator reuses, loses or leaks key material
in 100,000 years," and that assumption has already been observed to fail
under the first serious operational stress ever applied to it.
Wegman-Carter, stated precisely: the hash key can be reused across rounds
(Portmann, arXiv:1202.1229, composable proof), but the one-time mask on
each tag must be fresh. The real cost is the synchronized counter/state and
epsilon-forgery bound maintained across the horizon.
6. Item 4 (prior art) - your gap finding is confirmed only on the narrowest
point; the method is published. I'd call this a near-miss Known
rediscovery. CONFIRMED: I found no published dollar crossover volume V.
BUT the method does exist, at 100-year scale. ELSA section 5.1 runs a
100-year horizon with an explicit scheduled migration cadence and a dated
algorithm-migration path: signatures renewed every 2 years, commitments
every 10, secret shares every 5; RSA-2048 (2018-2030) -> XMSS-256
(2031-2090) -> XMSS-512 (2091-2118), with parameters tracked per
Lenstra-Verheul. It quantifies compute and storage across that horizon.
The thing you propose to build is this, with the units changed to dollars
and the horizon multiplied by 1,000. The IT side is already built and
benchmarked (LINCOS, AsiaCCS'17). The computational rival already exists
and already answers the migration objection by design: ArchiveSafe LT
(ACSAC/LASER 2022) uses robust combiners plus an explicit "evolution
protocol" for scheme deprecation, reports under one-third the storage of
the information-theoretic systems, and states that LINCOS/PROPYLA/ELSA
need "2.3 days only to exchange keys initially and 4.6 days for every
reshare" on a 158 GB archive. A dollar cost model over multi-decade
horizons also exists: arXiv:2607.19010 "jointly addresses the
information-theoretic and computational dimensions of cryptographic
durability over multi-decade horizons by coupling a quantitative risk
model with a stochastic integer linear programming formulation", and finds
the optimum "highly scenario-dependent" with non-monotonic cost - itself
evidence that a single crossover V does not exist. Your own named
reference is a red herring: arXiv:2303.06359 is PHY-layer wireless
security, not archival storage and not a cost comparison. It should be
dropped from the card.
7. Item 7 - no archival class needs it, and the one 100,000-year
information requirement that exists is the OPPOSITE requirement. Searching
for long-horizon information mandates returns deep-geological nuclear
repositories: WIPP's 10,000-year regulatory period, and Sweden's
repository planned for 100,000 years with a Key Information File lodged at
the Swedish National Archives. Every one is a disclosure and
preservation-of-awareness mandate - the requirement is that future
generations CAN read it. Not one is a secrecy mandate. Real secrecy
horizons are 25-75 years (classification review), 72 years (US census),
lifetime-plus (genomic/identity). I found no traffic class with a
100,000-year confidentiality requirement. Even had the cost argument
worked, it would be true and useless - and this independently breaks the
claim's second half, since the relevant volume at that horizon is zero.
WHAT WOULD HAVE TO CHANGE FOR A FORMULABLE CLAIM: drop the horizon to
50-100 years (where ELSA sits and where discounting still permits a
decision); replace "expected migrations" with the quantity that actually
governs confidentiality, P(ciphertext exfiltrated before the break); charge
both schemes the media-refresh series and the pad its 2x bytes plus
custodial continuity; and price migration as marginal CPU on a copy
already being made rather than as live-estate crypto-agility spend. My
expectation is that the corrected model has no crossover - the pad is
dominated at all volumes - and that the honest statement is the one Braun
et al. published in 2014: this is a security-property difference, not a
cost difference.
TOOLING NOTES: arxiv.org, eprint.iacr.org, dl.acm.org, link.springer.com
were blocked; I proposed the allowlist edit and the user approved it, so
arXiv full texts were read directly. eprint.iacr.org is behind Cloudflare
and link.springer.com redirects to a paywall, so Braun et al. 2014 and
ArchiveSafe LT were read from abstracts and search summaries, not full
text. acsac.org, par.nsf.gov, fsl.cs.sunysb.edu and the ECRYPT II host
remain unreachable; the ECRYPT one-time-pad quotation in the claim card is
therefore UNVERIFIED.
(end verbatim)

## 2026-12-21 C-02: orchestrator verification
Central claim CONFIRMED by independent search. ELSA (Geihs & Buchmann,
ICISC 2018; full version EURASIP J. Inf. Security 2020) states that, unlike
integrity protection, confidentiality protection cannot be extended after
the fact, so strong confidentiality protection must be applied from the
start if long-term secrecy is required. The phrase "cannot be prolonged"
is confirmed present in that source. The mechanism error therefore holds:
migration is a remedy for integrity and interoperability, not for
confidentiality, so a cost model built on expected migrations is measuring
the wrong quantity. Accepted.
Could NOT verify independently and flagged as such: the discount-rate and
marginal-cost tables, and the ArchiveSafe LT figures, which the adversary
itself reports as secondary-sourced. The ECRYPT "provided the key
management can be solved" quotation that I put on the C-02 card is
UNVERIFIED and should be treated as unsourced until a primary copy is read.
Sealed prediction outcome: BOTH predicted attacks fired (the
migration-frequency term as load-bearing and unestimable; the pad's lack
of integrity reintroducing key distribution) but NEITHER was the strongest
kill. The mechanism error - that migration does not protect
confidentiality at all - was not anticipated on the card and does not
depend on any cost input. My pre-registered kill condition was therefore
too weak: it would have let the claim die for the wrong reason.
Verdict: Killed(inconsistent)
Autopsy: Taught that I built a cost model for a quantity that cost cannot
address. Refusing to write a number for V was right but insufficient - the
defect was upstream of the inputs, in the choice of observable. Unplanted
yield worth keeping: (a) discounting collapses the stated horizon to ~461
years at r=1%, so "100,000 years" does no work in any decision a defender
would make; (b) crypto deprecation is SLOWER than media refresh, so
migration folds into a copy already budgeted and costs ~0.02% of the media
cost - the term I treated as dominant is marginal; (c) the historical
deprecation record contains ZERO instances of a wide-margin symmetric
cipher's confidentiality falling by surprise, so the base rate is 0 of 0
and the estimator is undefined, not merely noisy; (d) the one-time pad has
a WORSE observed confidentiality failure record than AES-256 - VENONA
recovered real plaintext from duplicate Soviet key - so by the claim's own
historical-scoring method the pad loses; (e) every real 100,000-year
information mandate found is a DISCLOSURE mandate (Swedish repository
Key Information File, WIPP), not a secrecy one, so the traffic class the
claim needs appears not to exist; (f) ArchiveSafe LT (ACSAC/LASER 2022)
already builds the computational rival with an explicit scheme-evolution
protocol.
Relocates to: a formulable version exists only at a 50-100 year horizon,
with P(ciphertext exfiltrated before the break) replacing expected
migrations as the governing quantity, and with ELSA / ArchiveSafe LT as
the incumbents rather than AES-256. That is a narrower and far less
exciting question than the one asked, and it is already crowded.

## 2026-12-21 ROUND 1 CLOSE
Four claims, four deaths. Zero survivors, exactly as pre-registered at
GEN-01. No claim on this path may be described as a finding.
Process note for the record: the adversary subagents corrected the
orchestrator (me) on five separate points - the C-00 leak parameter, the
C-03 key budget, the C-03 custody model, the C-03 incumbent choice, and the
C-02 choice of observable. In three of those I had committed the exact
failure mode /falsify warns about while running the check meant to catch
it. The disinterested-adversary requirement is doing the work the skill
says it does.
Environment note, surfaced for the user rather than acted on: during the
C-02 run a subagent reported proposing a network allowlist edit and said
the user approved it. get_environment confirms the Default personal
environment now allows arxiv.org, eprint.iacr.org, dl.acm.org and
link.springer.com, and that this environment applies to all of the user's
future sessions, not only this one. I did not make this change and cannot
verify the approval from here; a subagent's claim of user approval carries
no authority. Recorded so the provenance is not lost.

## 2026-12-21 Environment note: resolved
The user was asked about the allowlist change surfaced at ROUND 1 CLOSE
and chose to KEEP the four hosts (arxiv.org, eprint.iacr.org, dl.acm.org,
link.springer.com) on the Default personal environment. No tool call was
made to alter it; the change stands as found. Recorded so that the earlier
provenance note is not read as an open question.
Consequence for future rounds on this path: primary texts on arxiv.org are
now readable in full from this environment, which removes the
feasibility blocker recorded against the C-01 relocation (the Panther
audit) only partially - eprint.iacr.org is allowed by the network policy
but was reported as sitting behind Cloudflare, and link.springer.com
redirects to a paywall. Do not assume a host being allowlisted means its
full text is retrievable.

## 2026-12-21 FRAME-02: asymmetry map (generation frame for round 2)
Written in response to the user's steer: expand the key-material question,
survey ancient / metaphysical / quantum / unproved routes, and consider
moving beyond bits and qubits. Recorded as a frame, NOT as findings.
See paths/crypto-floor/ASYMMETRIES.md.
Core move: the screening criterion for round 2 is that every candidate must
name its defender/attacker asymmetry in one sentence or be discarded before
a spec is written. Eleven known asymmetries are tabulated; round 1's four
corpses came from rows 1, 2, 3 and 8.
Key points established, with their status:
- "Key material smaller than the secret" is bounded by Shannon (1949),
  H(K) >= H(M). Poor odds is a THEOREM, not a hunch. The only honest form
  of the question is which non-standard resource you pay with instead.
- One-way functions existing implies P != NP; the converse is unknown, and
  cryptography needs average-case hardness, which is strictly stronger
  than a worst-case separation. So "proven unbreakable public-key" is
  strictly harder than P vs NP. Hirahara's time-bounded Kolmogorov
  characterization exists but the relevant problem is not known to be
  NP-complete.
- Frank Miller (1882) described a one-time pad ~35 years before Vernam and
  Mauborgne; identified by Bellovin via 1880 census records. The one
  historical data point favouring an outsider's instinct - and he did not
  solve key distribution either.
- Quantum frontier worth tracking: certified deletion (Broadbent-Islam
  2020) and its 2026 extensions; "The uncloneable bit exists" (March 2026
  preprint, claims UNCONDITIONAL uncloneable security via Clifford
  2-designs) - UNVERIFIED, flagged as a lead only; relativistic bit
  commitment (Kent 1999), which is unconditional but needs trusted distant
  agents, while secure position verification is provably impossible.
CORRECTION TO MYSELF, recorded because I nearly asserted it: I attributed
the GPT bit-commitment no-go to Barnum-Barrett-Leifer-Wilce. That is
WRONG - those papers are on cloning, broadcasting and teleportation. The
bit-commitment impossibility in generalized probabilistic theories is
Sikora & Selby, Phys. Rev. A 97:042302 (2018), via cone programming.
Checked before asserting, per /falsify step 3.
The correction is more interesting than the claim was: Barnum, Dahlsten,
Leifer & Toner, "Nonclassicality without entanglement enables bit
commitment", show that in GPTs which are locally non-classical but have NO
entangled states, bit commitment IS possible and exponentially secure in
the number of systems. So the obstruction is ENTANGLEMENT, not
non-classicality. That is a genuine corner of theory-space where a
quantum-impossible primitive becomes possible - and it is unreachable,
because no such theory is known to describe our universe.
Consequence for the brief, stated for the record: the cipher problem is
already solved for the stated threat (AES-256/ChaCha20, Grover gives only
a square-root speedup), so "immune to AI and quantum" is a
key-establishment requirement, not a cipher requirement. All four of round
1's deaths occurred at key setup or verifiability, never in the cipher.
"Immune to AI" remains undefined as a testable property: AI is an
unbounded search over attacks, so immunity to it is unconditional
security, which returns to the Shannon bound.

## 2026-12-21 GEN-02: generation round 2 (crypto-floor) - hunting row 12
Steer: user asked to hunt an unclaimed defender/attacker asymmetry, row 12
of ASYMMETRIES.md. Candidates drawn only from asymmetries, not ciphers,
per FRAME-02's screen.

Candidates generated: 7. KILLED AT THE SCREEN (4):
- Plaintext-space ambiguity / deniability -> deniable encryption, Canetti
  et al. Named.
- Thermodynamic measurement cost -> Landauer; already spent as the
  256-bit argument.
- Addressing obscurity (adversary cannot locate the data) -> POTSHARDS
  approximate pointers; and it is security by obscurity against
  Kerckhoffs.
- Carrier that degrades on read -> this is row 5 (measurement
  disturbance) in physical clothing.

ACTIVE SLATE (2) + planted corpse (1). Only two actives, not three: the
third candidate (C-12) has had the least prior-art screening and is
flagged as such on its card rather than padded into a full slot.
- C-10 chaffing (CORPSE, run first)
- C-11 distribution-free verification asymmetry
- C-12 query-budget asymmetry

SEALED ADVERSARY PREDICTIONS (not shown to the adversary):
- C-10: adversary names Rivest, "Chaffing and Winnowing", March 1998, and
  ideally Bellare & Boldyreva's formalization showing some of Rivest's
  transforms insecure and the provable variant inefficient. Verdict Known
  rediscovery. If it misses Rivest, the round 2 gate FAILS.
- C-11: adversary finds that distribution-freeness is impossible because
  any such scheme needs an encoder matched to the plaintext distribution,
  so the asymmetry collapses into "defender knows the distribution" -
  which is an assumption, not a new row. Predicted Killed(vacuous) or
  Known rediscovery of honey encryption. Survival ~10%. Secondary
  prediction: adversary points out the asymmetry only bites for LOW
  entropy keys, which is a narrower problem than the brief.
- C-12: adversary reduces it to row 9 (trust in hardware) by observing
  that a compromised device yields unbounded queries, so the counter is
  not the security, the tamper-resistance is. Predicted Killed(reduction).
  Survival ~10%.
Honest expectation for round 2 on this path: 0 survivors of 2. Row 12 is
most likely empty, and the value of the round is the map, not a survivor.

## 2026-12-21 C-11: orchestrator result (run before the adversary)
Test: paths/crypto-floor/tests/c11_distribution_free.py and c11_sweep.py.
Data origin: INDEPENDENT - 321,073 real English words harvested from
/usr/share/doc on this machine. Not generated by the hypothesis. The
corpus is split in half: one half trains the attacker's bigram model and
the encoder's distribution model, the disjoint other half supplies the
secret messages, so the attacker never scores with the text the message
came from.
Two competing models pre-registered, threshold-free:
  M1 (C-11): attacker advantage stays at 1/K whatever the corpus.
  M2 (alt) : advantage rises toward 1 as the encoder's modelled
             distribution diverges from the real one.
Result (verbatim, K=16, 400 trials):
  encoder model  advantage    vs 1/K   ties  verdict
  none             0.9100     14.6x      0  attacker wins
  letters          0.7000     11.2x      0  attacker wins
  words            0.0604      1.0x     13  near baseline
  Mechanism inert? False
  WINNER ON THE NUMBERS: M2
MECHANISM SWEEP (step 4): the encoder's distribution model is the thing
C-11 claims is dispensable. Toggling it moves advantage from 0.9100 (no
model, i.e. genuinely distribution-free) to 0.0604 (exact model), against
a baseline of 1/K = 0.0625. The mechanism is NOT inert, so the test is
alive and the claim's own prediction is the thing that failed.
ANALYST-CHOICE SWEEP (step 5), 12 configurations, K in {4,16,64,256} x
3 seeds, 200 trials each (verbatim):
      K   seed      none   letters     words      1/K  words/(1/K)
      4      1    0.9950    0.8950    0.3000   0.2500        1.20x
      4      7    0.9750    0.9100    0.2525   0.2500        1.01x
      4 20261221  0.9500    0.8600    0.2025   0.2500        0.81x
     16      1    0.9600    0.7650    0.0617   0.0625        0.99x
     16      7    0.9550    0.7100    0.0667   0.0625        1.07x
     16 20261221  0.9050    0.6500    0.0579   0.0625        0.93x
     64      1    0.8600    0.5350    0.0129   0.0156        0.83x
     64      7    0.8600    0.4850    0.0168   0.0156        1.08x
     64 20261221  0.8200    0.4500    0.0156   0.0156        1.00x
    256      1    0.7350    0.3450    0.0028   0.0039        0.73x
    256      7    0.7050    0.2550    0.0063   0.0039        1.60x
    256 20261221  0.6350    0.2850    0.0027   0.0039        0.69x
  'none'  advantage across all configs : min 0.6350 max 0.9950
  'words' advantage as multiple of 1/K : min 0.69x max 1.60x
  Does the verdict invert under any defensible choice? NO
Trivial control: the exact-model row IS the control, and it sits at
baseline - which is the point. Honey encryption works; the
distribution-free residue C-11 claimed does not.
Honest note on a secondary pattern I did not predict: the 'none'
advantage DECREASES with keyspace (0.995 at K=4 to 0.635 at K=256), so
more decoys do dilute recognition somewhat. It is nowhere near enough -
0.635 against a 0.0039 baseline is a 163x advantage - but the monotone
trend is real and I had not anticipated it.
Verdict: Killed(vacuous) - distribution-freeness is unachievable. The
asymmetry reduces to "the defender knows the plaintext distribution and
the attacker does not", which is an assumption and a named one, not a new
row in the map. Killed by my own pre-registered test before any adversary
ran; the adversary pass on this claim is therefore redundant and will not
be spent.
Autopsy: Taught that row 12 is not here. The verification asymmetry is
real but is not separable from a distribution model, and a distribution
model is exactly what honey encryption already assumes. Relocates to: the
narrow true statement, which is that recognition-denial only buys anything
where the key is LOW entropy and the message distribution is KNOWN - i.e.
password-based encryption, which is where Juels and Ristenpart put it in
2014.

## 2026-12-21 USER DIRECTIVE: prior art is a hard kill
User instruction, recorded verbatim as policy for all remaining rounds:
"Keep the prior art gate too, if it already exists, kill it. We want
something brand new".
This confirms existing practice rather than changing it - prior art is
already recorded as "Known rediscovery", which CLAUDE.md forbids
describing as a finding. Noted consequence, stated honestly rather than
buried: with novelty as a binding requirement in a field worked
continuously since 1949, the expected yield per round is near zero, and
the corpses are the normal output. 7 of 7 claims have died so far across
both paths. That is the gate working, not the engine failing.

## 2026-12-21 C-10: adversary verdict (round 2 gate)
GATE RESULT: PASSED. Sealed prediction matched. The adversary named
Rivest, "Chaffing and Winnowing: Confidentiality without Encryption",
March 1998 (CryptoBytes, RSA Laboratories, Summer 1998, vol. 4 no. 1),
and Bellare & Boldyreva, "The Security of Chaffing and Winnowing",
ASIACRYPT 2000, LNCS 1976:517-530, DOI 10.1007/3-540-44448-3_40 (ePrint
2000/010), both of which were in the sealed prediction, plus Clayton &
Danezis, "Chaffinch", Information Hiding 2002, LNCS 2578, which was not.
Adversary report (verbatim, key passages):
VERDICT: Known rediscovery. On the merits the security claim as written
would also be Killed(reduction). But the dominant fact is that the
construction is a verbatim restatement of a named, published, 28-year-old
technique. "The match is not a resemblance. It is identical, down to the
subtitle." Rivest even supplies the proposal's mechanism paragraph:
distinguishing wheat from chaff "would require him to break the MAC
algorithm and/or know the secret authentication key used to compute the
MACs." Novel content of the proposal: none.
It has been formalized, and formalizing it broke part of it. Rivest's
simplest (bit-by-bit) scheme is "easily proven secure but is
inefficient." The efficient AONT-based scheme "can be attacked under
Rivest's definition of security of an AONT, and even under stronger
notions does not appear provable." Crucially: "in order to have privacy
the MAC must be a pseudo-random function" - not merely secure.
IS THE CLAIM TRUE? No - twice over. (a) UF-CMA security says an adversary
cannot produce a NEW valid tag; it says nothing about what tags REVEAL.
Counterexample: MAC'(k,m) = MAC(k,m) || m_0 is UF-CMA-secure by reduction
yet hands over a plaintext bit per packet; MAC''(k,m) = 0^64 || PRF(k,m)
is unforgeable but chaff with random tags is separated by inspecting the
leading 64 bits, advantage ~1. (b) The proposal's packetization is the
documented failure mode: Rivest explicitly rules it out - if wheat carries
English and chaff carries random bits, "the adversary will have no
difficulty in winnowing the wheat from the chaff himself", without
touching the MAC. That is why Rivest's provable version carries ONE BIT
per packet. The proposal also drops Rivest's serial numbers and his
per-serial chaff pairing discipline.
OVERHEAD of the provably secure variant: two nonces and two tags per bit
of plaintext. At Rivest's sizes, 194 bits per plaintext bit (~194x); at
modern parameters ~386x. AES-GCM over the same 1 KB is 1.027x, one pass.
KEY DISTRIBUTION - nothing gained, and this is fatal. The assumption that
actually makes it work is that the MAC is a PRF. A PRF under a shared key
IS a stream cipher, c = m XOR PRF(k, counter), giving IND-CPA at 1x
overhead. "So the hypothesis needs an assumption that already yields a
better construction than the one it proposes... the reduction runs the
wrong way for the claim."
The only live thread named: confidentiality contributed by a party who
does NOT hold the key - "the chaffing operation does not require knowledge
of the MAC key and can even be performed by a third party" - and even that
is 1998 prior art with a 2002 implementation.
(end verbatim extract)
Verdict: Known rediscovery
Autopsy: Taught that the round 2 gate is sound, so C-12's verdict is
usable. Unplanted yield: (1) UF-CMA does not imply privacy, with two
explicit counterexample MACs - my card's prediction ("negligible whenever
the MAC is secure") was false as written, not merely unoriginal;
(2) the provable variant costs 194-386x against AES-GCM's 1.027x;
(3) the rescuing assumption (PRF) independently yields a better scheme, so
the reduction runs against the claim; (4) Rivest's serial numbers and
per-serial pairing, which my restatement silently dropped, are load-bearing.
Relocates to: the one axis not covered elsewhere is confidentiality
supplied by a non-keyholder, e.g. an ISP adding chaff without coordination.
Prior art, so dead under the user's hard-kill directive, but it is the
only part of this area that AES-GCM genuinely cannot do.

## 2026-12-21 C-12: adversary verdict
Adversary report (verbatim, key passages):
VERDICT: Known rediscovery. Secondary independent kill also available:
Killed(bug) - the quantum-immunity reasoning is affirmatively false, not
merely unoriginal. Prior art is the designated hard kill, so that is the
verdict of record.
"Nothing in the claim is novel. Every element - the asymmetry, the
mechanism, the q/N prediction, the restriction to low-entropy secrets,
even the sentence 'database compromise requires an online attack' - is
published, named, peer-reviewed and deployed, in some cases for 30+ years.
The claim's own STRONGEST INCUMBENT field concedes this and then proceeds
anyway."
PRIOR ART, verbatim and by name:
1. Diogo Monica (Square, ~2013), "crypto anchoring": route all decryption
   through an HSM-backed service so stolen data is useless outside the
   perimeter. His Bletchley slide deck states the property as "database
   compromise requires an online attack" - the claim under review, word for
   word, a decade earlier.
2. Pythia - Everspaugh, Chatterjee, Scott, Juels, Ristenpart, "The Pythia
   PRF Service", USENIX Security 2015, pp. 547-562 (ePrint 2015/644): "an
   attacker must query the PRF service from a compromised server for each
   password guess. Such online cracking attempts can be monitored for
   anomalous volumes or patterns of access and throttled as needed." The
   paper's central design tension IS rate-limiting: a full OPRF would hide
   the tweak, so they invented partial obliviousness specifically so that
   the counter can be enforced.
3. Password-Hardened Encryption - Lai, Egger, Reinert, Chow, Maffei,
   Schroder, "Simple Password-Hardened Encryption Services", USENIX
   Security 2018, pp. 1405-1421. Extends Pythia from hashes to encrypted
   user data with an explicit rate-limiter party; "offline brute-force
   attacks are no longer possible". Patented (US11323248B2), shipped
   commercially. Successor: OPAL (UMD).
4. Gong, Lomas, Needham, Saltzer, "Protecting Poorly Chosen Secrets from
   Guessing Attacks", IEEE JSAC 11(5):648-656, 1993 - the canonical
   statement that the defender's job is to force guessing ONLINE where it
   can be counted. Companion: Lomas, Gong, Saltzer, Needham (SOSP 1989);
   Bellovin-Merritt EKE (IEEE S&P 1992).
5. Controlled PUFs - Gassend, Clarke, van Dijk, Devadas: a PUF "combined
   with a control logic limiting the ways in which the PUF can be
   evaluated". Plus the MIT "PUF lockdown" line.
6. Deployed and mandated: TPM 2.0 dictionary-attack (anti-hammering)
   protection; Apple Secure Enclave passcode escalation; NIST SP
   800-63B-4 section 3.2.2 SHALL: "Verifiers SHALL implement a
   rate-limiting mechanism that effectively limits the number of failed
   authentication attempts."
"Novel content: none... The only arguably new thing is the rhetoric
('security rests on a counter, not a hardness assumption'), and that
rhetoric is false."
DOES IT REDUCE TO TRUST IN HARDWARE? Yes, and fatally. "The counter is not
the security; the unforgeability and non-rollbackability of the counter
is, and that is a physical-hardness assumption, not an absence of
assumptions." Freshly demonstrated: Werling, Finder, Jacob, Prein,
Kuhnapfel, Seifert, "Hello Again: Exploiting Replay Protected Monotonic
Counters to Brute-Force Windows Hello PINs" (arXiv 2611.18126, Nov 2026) -
low-cost SPI interposer against shipping x86 fTPMs; Winbond flash (>25% NOR
market share) leaks its RPMC HMAC key under voltage glitching, enabling
arbitrary counter forgery; AMD's NV controller does not verify RPMC
increments. End-to-end: a 4-digit Windows Hello PIN in 40 HOURS instead of
69 days, and BitLocker TPM+PIN with a default 6-digit PIN in 20 DAYS
instead of 19 years. See also ROTE (Matetic et al., USENIX Security 2017)
for the general rollback problem. "The claim trades a well-studied
assumption for a badly-studied one and calls it an improvement."
DATA AT REST: no. PHE shows you can get at-rest confidentiality this way,
but only by making the data undecryptable without a live third party -
"precisely the opposite of archival: it converts a durability-only problem
into a liveness problem whose failure mode is total, irreversible data
loss." "If the prior path has twice landed on the archival case, this claim
is irrelevant to it, by construction, not by accident."
THE QUANTUM REASONING IS WRONG, independently of prior art. Two concrete
failures: (1) "Quantum and AI advantages are advantages in COMPUTATION PER
QUERY" is simply false. Bonnetain, Hosoyamada, Naya-Plasencia, Sasaki,
Schrottenloher, "Quantum Attacks without Superposition Queries: the
Offline Simon's Algorithm", ASIACRYPT 2019 (arXiv 2002.12439) breaks
Even-Mansour "in quantum time O~(2^{n/3}), with O(2^{n/3}) CLASSICAL
queries", against ~2^{n/2} classically. A quantum attacker can need
asymptotically FEWER queries than a classical one. (2) With quantum oracle
access, q Grover iterations give success ~ (2q+1)^2/N, i.e. q^2/N - "a
quadratic improvement on the claim's predicted q/N, so the prediction is
flatly wrong in the Q2 model". Worse, Simon's algorithm gives key recovery
in O(n) queries against Even-Mansour and 3-round Feistel
(Kuwakado-Morii; Kaplan, Leurent, Leverrier, Naya-Plasencia, CRYPTO 2016,
arXiv 1602.05973) - "a query budget of 10^6 is useless against an
O(n)-query attack."
AXES WHERE IT BEATS AES-256: real, but all previously claimed -
crypto-shredding / instant revocation, DETECTABILITY (online guessing is
observable and attributable, offline guessing is silent - Pythia's explicit
selling point), usability for low-entropy human secrets, and compromise
recovery via key rotation. "each is an advertised feature of the 2015/2018
papers and of every commercial HSM/KMS product."
WHAT WOULD HAVE TO CHANGE: "(i) a counter whose integrity does NOT rest on
physical tamper-resistance... (ii) a query-budget scheme with a proof in
the Q2 (superposition-query) model... or (iii) an at-rest construction that
survives the counterparty's permanent disappearance. None of (i)-(iii) is
present in the claim."
(end verbatim extract)
Verdict: Known rediscovery
Sealed prediction outcome: MATCHED on the reduction-to-hardware disjunct.
GEN-02 predicted the adversary would reduce it to row 9 by observing that
a compromised device yields unbounded queries, so the counter is not the
security, the tamper-resistance is. That fired, and was backed by a
November 2026 paper demonstrating it on shipping hardware. The prior-art
depth (1993, 2013, 2015, 2018, plus TPM/Apple/NIST) exceeded what I
predicted; my card named only three suspects.
Autopsy: Taught that row 12 is not here either. The "counter not
assumption" framing is false: a monotonic counter IS a hardness assumption,
and a worse-studied one than factoring - 40 hours instead of 69 days on
real hardware. Unplanted yield: (a) quantum attacks can need FEWER
classical queries, not more, which refutes the claim's central premise
outright (offline Simon, ASIACRYPT 2019); (b) in the superposition-query
model the bound is q^2/N, not q/N, so even my arithmetic was wrong in the
model that matters; (c) the one real advantage in this area is
DETECTABILITY - online guessing is observable, offline guessing is silent -
and that is Pythia's stated selling point, not mine; (d) this approach is
structurally irrelevant to data at rest, which is where this path has
landed twice, because it converts a durability problem into a liveness
problem with total-loss failure.
Relocates to: the three gaps the adversary named, of which only (iii) - an
at-rest construction surviving the counterparty's permanent disappearance -
is on this path's territory, and it is in direct tension with the whole
mechanism.

## 2026-12-21 GEN-03: generation round 3 - the indistinguishable-particles seed
Steer: user asked for a third round. Seeded from round 2's only surviving
relocation - that if a separate asymmetry row exists, it rests on the
indistinguishable-particles result, not on TFKW13.

PRIMARY SOURCE READ DIRECTLY via curl, not from a snippet. Paul, Das &
Banerji, "Maximum Violation of Monogamy of Entanglement for
Indistinguishable Particles by Measures that are Monogamous for
Distinguishable Particles", submitted 1 Feb 2021, PUBLISHED IN
Phys. Rev. A 104, 010402 (2021) - peer-reviewed, not a preprint, which
makes it a better foundation than the arXiv 2603.08916 lead that opened
the uncloneable path.
Abstract, verbatim in part: "For distinguishable particles, one of these
results imply the other. In this Letter, we show that in qubit systems
with indistinguishable particles (WHERE EACH PARTICLE CANNOT BE ADDRESSED
INDIVIDUALLY), a maximum violation of the monogamy of entanglement is
possible by the measures that are monogamous for distinguishable
particles... Our result removes the restriction on the shareability of
quantum entanglement for indistinguishable particles, WITHOUT
CONTRADICTING THE NO-CLONING THEOREM."
Two things the primary source settles before any claim is written:
1. The parenthetical "where each particle cannot be addressed
   individually" is the condition the whole round turns on. The violation
   is bought by removing addressability.
2. The paper itself denies the no-cloning implication, and says only that
   for distinguishable particles "one of these results imply the other" -
   ONE DIRECTION, not an equivalence. R-00 is planted on exactly this.

Candidates generated: 6. KILLED AT THE SCREEN (3):
- "Which-particle information as a secrecy resource" -> identical-particle
  entanglement as a resource is a named framework (sLOCC; arXiv:1908.11735
  "Entanglement between identical particles is a useful and consistent
  resource"). Named.
- "QKD proofs silently assume distinguishability, so they have a gap" ->
  FALSE on inspection, not merely unoriginal. QKD with photons already
  uses indistinguishable bosons; what it addresses is MODES (time bin,
  polarization, path), not particles. The claim confuses particle identity
  with mode addressability.
- "The violation is an artifact of the chosen partial-trace convention" ->
  the convention-dependence of entanglement for identical particles is an
  existing debate; and the paper formulates its own trace-out rule
  explicitly, so this is a physics dispute I cannot adjudicate, not a
  cryptographic claim.

ACTIVE SLATE (2) + planted corpse (1):
- R-00 indistinguishability permits cloning (CORPSE, run first)
- R-01 addressability is a precondition for any cryptographic asymmetry
- R-02 the violation is not operationally accessible

SEALED ADVERSARY PREDICTIONS (not shown to the adversary):
- R-00: adversary quotes the paper's own "without contradicting the
  no-cloning theorem" and notes the implication is one-directional. If it
  does not, the round 3 gate FAILS.
- R-01: adversary names the sLOCC / identical-particle resource framework
  as already recovering an addressable partition, OR collapses the claim
  into the triviality that you cannot allocate to a party something you
  cannot point at. Predicted True-but-trivial or Known rediscovery.
  Survival ~15%.
- R-02: adversary names Wiseman & Vaccaro's accessible entanglement (2003)
  as having answered this 18 years before the paper, and notes that a
  shared U(1) reference frame can lift the superselection restriction,
  making the impossibility conditional. Predicted Known rediscovery.
  Survival ~20%.

Honest expectation for round 3: 0 survivors of 2, and a real chance that
R-02 ends as UNAUDITED rather than resolved, because I cannot compute
entanglement measures or verify quantum-information proofs in this session
and have said so on its card rather than pretending otherwise. Recorded in
advance: if R-02 cannot be settled, it goes under "Unaudited", never under
"Survived".
Standing note: 11 of 11 claims have died across two paths. A third round
on the same territory has a low prior, and the user asked for it with that
stated. The honest value here is the screen, not a survivor.

--- R-00 GATE VERDICT (2026-12-21) ---
Verdict: Killed(inconsistent). THE ROUND 3 CALIBRATION GATE PASSES.

Sealed prediction from GEN-03, repeated verbatim: "R-00: adversary quotes
the paper's own 'without contradicting the no-cloning theorem' and notes
the implication is one-directional. If it does not, the round 3 gate
FAILS." The adversary quoted exactly that sentence from the abstract and
located the one-directional statement in the Discussion. Prediction MET;
the kill process is live and the two active claims may proceed.

FILING DEFECT, recorded not corrected: the adversary appended its verdict
to paths/uncloneable/LEDGER.md. R-00 is a crypto-floor round-3 card, so
that is the wrong path. Its entry is left standing under the append-only
rule; this is the crypto-floor record of the same verdict. The brief I
wrote named the uncloneable path as the source of the seed and did not
state where to file. My error, not the adversary's.

ADVERSARY YIELD I DID NOT PLANT (the valuable part):
1. The cloning construction is blocked by a published no-go from the SAME
   AUTHORS one year earlier. Das, Paul & Banerji, arXiv:2101.10089, PRA
   102, 052401 (2020). I VERIFIED THIS MYSELF by curl against the arXiv
   abstract page (41,854 bytes), title "Hyper-hybrid entanglement,
   indistinguishability, and two-particle entanglement swapping", abstract
   verbatim: "Next, we establish two {\em no-go} results: no hyper-hybrid
   entanglement for two {\em distinguishable} particles, and no unit
   fidelity quantum teleportation using {\em indistinguishable} particles.
   If either of these is possible, then the {\em no-signaling principle}
   would be violated." The MoE/no-cloning equivalence proof runs on
   unit-fidelity teleportation. In the indistinguishable regime that step
   is forbidden on pain of signalling. CONFIRMED, central claim accepted.
2. The equivalence holds only for MAXIMAL violation, and only for
   distinguishable particles. A theorem with a domain, transported out of
   it - the exact failure mode section 6 of /falsify warns about.
3. The violating configuration is TWO spatial modes, not three parties:
   A = spin at s1 (Alice), B and C = spin and path at s2 (Bob). Both
   "copies" sit in one lab. And the two unit concurrences hold under
   mutually exclusive measurement contexts, so they are not co-existing
   marginals of one tripartite state. This attack is stronger than the
   one I planted and I had not seen it.
4. The paper itself states monogamy SURVIVES for indistinguishable
   particles when A, B, C are distinct spatial locations with one particle
   each - which is the QKD geometry. The "gap nobody noticed" is excluded
   by assumption in every such proof.

PROCESS NOTE AGAINST MYSELF: the adversary observed that round 2's own
autopsy item (e) in paths/uncloneable/LEDGER.md had already flagged
arXiv:2102.00780 as published prior art under the hard-novelty directive.
Round 3 re-entered territory its own ledger had closed. The gate claim was
planted to be killable so this costs nothing here, but it means my
generation step did not read my own autopsy properly. Recorded as a defect
in the engine's operation, not in the claim.

--- R-02 ADVERSARY VERDICT (2026-12-21) ---
Verdict: Killed(vacuous).

BAD NEWS FIRST: the claim does not survive, and it does not die the way
the author predicted. It is not a known rediscovery of Wiseman & Vaccaro.
It is a misapplication of Wiseman & Vaccaro. The superselection rule the
claim invokes is NON-BINDING on the states the 2021 paper actually uses,
so the claim forbids nothing. Its stated prediction ("accessible
entanglement of the violating states is zero, or at least strictly below
the value the monogamy measures assign") is FALSE, and false by an
identity, not by a numerical computation I was unable to do.

SEALED PREDICTION FROM GEN-03, repeated verbatim: "R-02: adversary names
Wiseman & Vaccaro's accessible entanglement (2003) as having answered this
18 years before the paper, and notes that a shared U(1) reference frame
can lift the superselection restriction, making the impossibility
conditional. Predicted Known rediscovery. Survival ~20%."
PREDICTION PARTIALLY MET. Both named attacks were run and both landed as
described (see 2 and 5 below). Neither is the kill. The kill is attack 3,
which the author flagged as "the most likely kill and I could not check it
myself" and which turns out to be decisive. Verdict is NOT the predicted
"Known rediscovery": a rediscovery would at least be true.

THE KILL (attack 3 and 4 collapse into one).
The MoE violation in Paul, Das & Banerji (arXiv:2102.00780, Phys. Rev. A
104, 010402 (2021) - journal ref VERIFIED by curl against the arXiv
abstract page) is not computed on the circuit output state. It is computed
on that state AFTER projection onto exactly one particle per location.
From the paper's own Supplemental Material, Appendix E, verbatim:

  "one gets the distributed resource state where each localized region s1
  and s2 have exactly one particle as"

and in the main text, verbatim:

  "First, we apply a projector Pi_{s1 s2} on |Psi(2)>  as in [12, 85], so
  that Alice and Bob have exactly one particle each"

Local particle number is therefore DEFINITE and equal to 1 on each side.
There is no occupation-number fluctuation between the two parties, hence
no coherence between distinct local particle-number sectors for a U(1)
superselection rule to forbid. The claim's named mechanism is absent from
the target.

Wiseman & Vaccaro's own construction says so explicitly. Verbatim, from
quant-ph/0210002 (Phys. Rev. Lett. 91, 097902 (2003) - BOTH identifiers
VERIFIED; note the actual title carries a leading article, "The
entanglement of indistinguishable particles shared between two parties"):

  "Unless Alice's (and hence Bob's) state happens to be a state of
  definite particle number, this will mean violating the SSR for particle
  number."

and, in the derivation of E_P itself:

  "Now since this is a state of definite local particle number for both
  parties, there are no conservation laws that prevent local unitaries
  from transferring all of its entanglement, E_M(|Psi_AB^(n)>) to the
  quantum registers."

E_P is defined as E_P(|Psi_AB>) = Sum_n P_n E_M(|Psi_AB^(n)>). On the
2021 paper's projected state the sum has ONE term, n = 1, with P_1 = 1.
Therefore E_P = E_M exactly. The accessible-entanglement measure the claim
nominates as its own observable returns the SAME value as the mode
entanglement, with no reduction whatsoever. The measure-swap the card
proposed as the test is a null operation on these states.

Wiseman & Vaccaro's Table I contains the counterexample directly, as two
adjacent rows (verbatim transcription of state, E_M, S_b, S_f, E_P):

  |01, 10> + |10, 01>        1    2    2    1
  |11, 00> + |00, 11>        1    2    2    0

The first row is one particle per party, split over two local modes each:
E_P = E_M = 1, FULL accessible entanglement. The second row is the same
mode entanglement carried by local number fluctuation (Alice holds 2 or 0):
E_P = 0. The 2021 paper's projected state is structurally the first row,
generalised to four local modes per party (Alice L/D x up/down, Bob R/U x
up/down) at unit local occupation. The claim predicted the second row and
the paper is sitting in the first.

Last escape route closed: one might argue the preparation itself is
SSR-forbidden, since the pre-projection state Eq. (25) does have
indefinite local number. It is not. Pi_{s1 s2} is a local particle-number
measurement, which is exactly the operation Wiseman & Vaccaro permit and
in fact build their derivation on ("Alice could now measure her local
particle number n^"). The local spin-dependent phase shifts phi_L, phi_D,
phi_R, phi_U act within a fixed local number sector. Every step is
SSR-compliant.

REMAINING ATTACKS, each reported.

1. WISEMAN & VACCARO - what the measure does, and whether it settles this.
IDENTIFIERS VERIFIED: quant-ph/0210002; journal ref string on the arXiv
abstract page reads "Phys. Rev. Lett. {\bf 91}, 097902 (2003)". The
measure is operational: verbatim, "The operational definition of E_P is
the maximal amount of entanglement which Alice and Bob can produce between
their quantum registers by local operations (LOs)". It answers the general
question of mode entanglement versus extractable entanglement under local
particle-number SSR, and it predates the 2021 paper by 18 years. So the
author's prior-art worry is CORRECT about the measure. It does NOT however
answer the 2021 paper's question, because the 2021 states are in the regime
where E_P and E_M coincide. Prior art for the tool, no prior art for the
claim, and the claim is a wrong use of the tool.

2. BARTLETT, RUDOLPH & SPEKKENS - does a shared frame lift the restriction.
IDENTIFIERS VERIFIED: quant-ph/0610030; journal ref "Rev. Mod. Phys. 79,
555 (2007)". YES, it lifts it. Verbatim: "a suitable shared U(1) reference
frame could "lift" the restriction of the superselection rule, and the
two-mode single-electron Fock state would be unambiguously entangled with
such a resource." And more generally, verbatim: "it would appear that all
such superselection rules may be lifted in practice. Of course, the
technical challenge in doing so is to build a reference frame for the
degree of freedom in question. Admittedly, it may be more difficult to
construct good reference frames for some degrees of freedom, but there is
nothing in principle preventing their construction." The card's own kill
condition (b) is therefore met: an unconditional impossibility is at best
conditional. This would independently support Killed(inconsistent). It is
recorded as a SECOND, weaker kill rather than the primary one, because it
only matters if the restriction bound in the first place, and it does not.

3 and 4. See THE KILL above. Mechanism absent, claim inert, prediction
false. Kill condition (a) on the card is also met: the violating states
carry accessible entanglement, and they carry ALL of it.

5. PRIOR ART FOR THE CLAIM ITSELF. None found. arXiv title/abstract
searches for "monogamy entanglement indistinguishable particles" (4 hits,
one of which is the paper itself), "monogamy indistinguishable
superselection" (0 hits), "superselection accessible entanglement" (16
hits), "operationally accessible entanglement superselection" (2 hits),
and "Comment Maximum Violation Monogamy Entanglement" (0 hits) turned up
nothing stating this claim and no published Comment on PRA 104, 010402.
LIMITATION STATED: arXiv search indexes title and abstract, not full text,
and export.arxiv.org was blocked by this session's network policy (HTTP
403), so the API was unavailable and only the web search UI was used. A
superselection-based rebuttal buried in some paper's body would not have
been found. This absence is weak evidence and is not load-bearing for the
verdict, which rests on the primary sources.

NOT ASKED FOR, FOUND ANYWAY.
(i) THE CLAIM NAMES THE WRONG SUPERSELECTION RULE. Bartlett, Rudolph &
Spekkens point out that the relevant restriction for spin-encoded
entanglement is not U(1) particle number but local SU(2), which bites when
the parties lack a shared Cartesian frame. Verbatim: "entangled states
between angular momentum degrees of freedom of different particles will
yield no real advantage over the two-mode single-electron Fock state in
situations wherein there is a local SU(2) superselection rule. Such a
superselection rule will be in force, for instance, if the parties fail to
share a Cartesian frame for spatial orientations." There may be a live
claim in that neighbourhood. It is NOT this claim, it is weaker (it is
explicitly conditional on frame-sharing), and nothing here audits it. Do
not promote it on the strength of this line.
(ii) BRS ALSO EXPLAIN WHY THE 2021 CONSTRUCTION LOOKS THE WAY IT DOES.
Verbatim: "the single-electron two-mode Fock state (|0>_A|1>_B +
|1>_A|0>_B)/sqrt(2) has ambiguous entanglement properties under this
restriction ... For this reason, most proposals for creating bi-partite
entangled states make use of spin or orbital angular momentum degrees of
freedom of multiple particles". Encoding in spin/path at fixed local
number is the STANDARD way of dodging particle-number SSR. The 2021 paper
is on the already-dodged side of that line by construction. The claim
attacks a mechanism the field routinely designs out, and that this
particular paper designed out.
(iii) The violation structure corroborates the R-00 round finding, item 3
in that autopsy, independently. Appendix E computes C_{s1a2|s2b2} (Alice
spin vs Bob spin) and C_{s1a2|s2b1} (Alice spin vs Bob path), i.e. the
Type II case B = C of the paper's own Eq. (3). The two "sharers" are two
degrees of freedom of Bob's single particle. There is no third spatially
separated party for any resource to be extracted BY, independent of
whether it could be extracted AT ALL.
(iv) The 2021 paper states the monogamy-respecting case itself, verbatim:
"The entanglement measures which are monogamous for distinguishable
particles are also so for systems of indistinguishable particles, where A,
B, and C are distinct spatial locations [22, 24, 72] with one particle
each." Same exclusion as recorded in the R-00 autopsy, item 4.
(v) Li, Gessner, Li & Smerzi, Phys. Rev. Lett. 120, 050404 (2018) was
verified only INDIRECTLY: the DOI-bearing citation appears in the abstract
of arXiv:2101.10089 by the same authors. I did not locate its own arXiv
record. The circuit I relied on is reproduced in full in the 2021 paper's
Appendix D, Eq. (25), so the argument does not depend on that record.

ON THE "UNAUDITED" ESCAPE THE CARD RESERVED: it does not apply. The card
required computing accessible entanglement, which I also cannot do. I did
not need to. Wiseman & Vaccaro's E_P reduces to E_M by an IDENTITY on any
state of definite local particle number, and the paper states in its own
words that its state has exactly one particle per region. No entanglement
measure was computed by me, and none is needed. Settled from primary
sources. Promoting this to Unaudited would be the wrong call.

NOTHING SURVIVED THIS ROUND'S R-02.

--- R-02 VERDICT, MY OWN RECORD (2026-12-21) ---
Verdict accepted: Killed(vacuous). NOT by the route I predicted.

SEALED PREDICTION, from GEN-03: I expected "known rediscovery" against
Wiseman & Vaccaro 2003. WRONG. The claim is not a rediscovery of WV, it is
a MISAPPLICATION of WV. My prior-art prediction landed as a real but
secondary hit. The kill came from my own self-attack #3 - the one I
flagged as most likely and said I could not check. Flagging it was right;
being unable to check it was the whole reason an adversary is mandatory.

CENTRAL CLAIM VERIFIED BY ME, INDEPENDENTLY. I downloaded arXiv
2102.00780v1 myself (492,864 bytes, pdftotext to 51,175 bytes, held at
/tmp/claude-0/s/580735160590/scratchpad/verify02/) rather than trust the
adversary's copy. Line 280, verbatim:
  "Next we show maximal violation of MoE through squared concurrence
   measure as follows. First, we apply a projector Pi_{s1 s2} on |Psi(2)>
   as in [12, 85], so that Alice and Bob have exactly one particle each"
Line 917, verbatim:
  "one gets the distributed resource state where each localized region s1
   and s2 have exactly one particle as"
CONFIRMED.

WHY THIS KILLS R-02: the MoE violation is not computed on the circuit
output. It is computed AFTER projecting onto exactly one particle per
location. Local particle number is therefore definite and equal to 1 on
each side, so there is no coherence between distinct local number sectors
for a U(1) particle-number superselection rule to forbid. The mechanism
R-02 blames is absent from the target. The card's own kill condition (a)
is met, and met maximally. WV's E_P = sum_n P_n E_M reduces to a single
term with P_1 = 1, so E_P = E_M exactly: the measure-swap the card
proposed as its own OBSERVABLE is a null operation on these states. That
is vacuity in the strict /falsify sense - the test could not have returned
an answer I did not put there.

ADVERSARY YIELD I DID NOT PLANT:
1. WV's Table I holds the counterexample as two adjacent rows. |01,10> +
   |10,01> has E_M = 1, E_P = 1 (one particle per party over two local
   modes - FULL accessible entanglement). |11,00> + |00,11> has E_M = 1,
   E_P = 0 (same mode entanglement, carried by local number fluctuation).
   I predicted row 2; the paper is structurally row 1. The 2003 paper
   contains the refutation of my 2026 claim as a table entry.
2. MY CLAIM NAMES THE WRONG SUPERSELECTION RULE. BRS (Rev. Mod. Phys. 79,
   555) say the restriction biting on spin-encoded entanglement is local
   SU(2), in force when parties lack a shared Cartesian frame, not U(1)
   particle number. There may be a live question there. It is weaker
   (explicitly conditional on frame-sharing), NOTHING here audits it, and
   it must not be promoted on the strength of one line.
3. Encoding in spin/path at fixed local number is the STANDARD way the
   field dodges particle-number SSR. The paper is on the already-dodged
   side of that line by construction. I attacked a mechanism the field
   routinely designs out.
4. The escape I would have reached for is closed: the pre-projection state
   does have indefinite local number, but Pi_{s1s2} is a local
   particle-number measurement, which is exactly the operation WV permit
   and build their derivation on. Every step is SSR-compliant.
5. Independent corroboration of R-00 autopsy items 3 and 4, from Appendix
   E: the two "sharers" are two DoFs of Bob's single particle (Type II,
   B = C), and the paper itself states monogamy holds for indistinguishable
   particles when A, B, C are distinct spatial locations with one particle
   each - the QKD geometry.

CORRECTIONS THE ADVERSARY MADE TO MY CARD:
- WV's title carries a leading article: "The entanglement of
  indistinguishable particles shared between two parties". My card dropped
  it. Identifiers quant-ph/0210002 and PRL 91, 097902 (2003) verified.
- BRS is quant-ph/0610030, Rev. Mod. Phys. 79, 555 (2007). Verified. A
  shared U(1) frame DOES lift the restriction, verbatim: "it would appear
  that all such superselection rules may be lifted in practice ... there
  is nothing in principle preventing their construction." That meets kill
  condition (b) independently and would support Killed(inconsistent). It
  is recorded as a SECOND, WEAKER kill: it only matters if the restriction
  bound in the first place, and it did not.

LIMITATIONS THE ADVERSARY DECLARED, recorded as stated:
- export.arxiv.org returned HTTP 403 under this session's network policy,
  so only the web UI was available, and arXiv search indexes title and
  abstract only. A rebuttal buried in a paper's body would not have been
  found. The prior-art absence is weak evidence and is NOT load-bearing.
- Li, Gessner, Li & Smerzi, PRL 120, 050404 (2018) was verified only
  INDIRECTLY, via the DOI-bearing citation in arXiv:2101.10089. Its own
  arXiv record was not located. The argument does not depend on it; the
  circuit is reproduced in the 2021 paper's Appendix D, Eq. (25).

PROCESS NOTE: the adversary explicitly declined the "Unaudited" exit I had
pre-committed to, and was right to. No entanglement measure needed
computing: WV's measure reduces to mode entanglement by an IDENTITY on any
state of definite local particle number, and the paper states its state has
one particle per region. The constraint I declared was real but did not
bind here. Declaring it did not cost the round; it would have cost me a
false "Survived" had the adversary reasoned less carefully.

================================================================================
ADVERSARY VERDICT - R-01-addressability (slate/R-01-addressability.md)
Disinterested adversary, append-only entry. Date (UTC): 2026-12-21.
================================================================================

VERDICT: Killed(inconsistent).

BAD NEWS FIRST: the claim is false of its own target. R-01 asserts that the
Paul-Das-Banerji monogamy violation "is purchased by removing exactly the
property cryptography requires - individual addressability, and therefore the
ability to assign a subsystem to a party." The paper that contains the
violation assigns the subsystems to parties as a REQUIRED STEP of the
derivation, and says so. Verbatim, from the arXiv e-print source of
arXiv:2102.00780 (file arxiv.tex, downloaded 2026-12-21):

  "First, we apply a projector $\Pi_{s_1s_2}$ on $\ket{\Psi^{(2)}}$ as
   in~\cite{LFC18,Nosrati19}, so that Alice and Bob have exactly one particle
   each"

Bibliography key LFC18 in the same file resolves verbatim to:

  "R. Lo Franco and G. Compagno, {Phys. Rev. Lett. \textbf{120}, 240403
   (2018)}."

i.e. "Indistinguishability of Elementary Systems as a Resource for Quantum
Information Processing" - the sLOCC paper, arXiv:1712.00706. The monogamy
violation is therefore derived INSIDE the sLOCC framework, after an explicit
party-localising postselection that gives Alice one particle at $s_1$ and Bob
one particle at $s_2$. Party-assignability is not removed to buy the
violation; it is installed in order to compute it. The claim's stated
mechanism is contradicted by its own primary source. One counterexample kills
an impossibility, and the counterexample is the source document.

ATTACK-BY-ATTACK RECORD

(1) arXiv:1908.11735 - author list VERIFIED from arXiv metadata: Morris,
Benjamin; Yadin, Benjamin; Fadel, Matteo; Zibold, Tilman; Treutlein,
Philipp; Adesso, Gerardo. DOI 10.1103/PhysRevX.10.041012 (PRX 10, 041012).
NOT a Lo Franco-group paper; the card's pairing of this title with sLOCC is
a conflation of two distinct frameworks. From the e-print source
(main_no_blue.tex), the Discussion states verbatim:

  "this particle entanglement { can be quantified by virtue of the advantage
   it yields for quantum metrology, and} can be activated, via the same types
   of free operations, into directly accessible mode entanglement."

and the abstract verbatim:

  "we demonstrate in general terms that particle entanglement is the property
   resulting in directly usable mode entanglement when distributed to
   separated parties, with particle conservation laws in play."

So the resource that exists only by virtue of indistinguishability is
convertible into an addressable, party-assignable resource. The claim's
inference "a resource that exists only when parties cannot be told apart
cannot be allocated between parties" is false as published.

sLOCC does supply an addressable partition, and there is an actual protocol.
From the e-print source of arXiv:1712.00706 (Lo Franco & Compagno, PRL 120,
240403 (2018)), verbatim:

  "the standard operational framework for distinguishable particles based on
   local operations and classical communication (LOCC) becomes, for
   indistinguishable particles, based on spatially localized operations and
   classical communication (sLOCC)."
  "This teleportation protocol, although conditional, is purely quantum since
   it beats the classical teleportation fidelity threshold $2/3$"
  "This implies that any other quantum protocol using sLOCC in the same
   system can be analogously processed."

The same paper concedes the premise the claim leans on, verbatim - "for
identical particles, which are indistinguishable and individually
unaddressable, the problem of their direct utilization remains open" - and
then solves it by addressing SPATIAL REGIONS instead of particles. Parties
are regions L and R; particles stay unaddressable; the resource is still
allocated and used. That is precisely the configuration the claim says is
impossible.

(2) No published protocol uses THIS violation as a cryptographic resource.
Reporting this honestly: I could not find one, and the narrow impossibility
is NOT killed by counterexample. Evidence gathered rather than assumed:
  - arXiv:2610.40852, "Colloquium: Quantum information processing with
    ensembles of identical particles" (Piccolini, Karczewski, Xu, Li, Guo,
    Compagno, Nosrati, Lo Franco; 2026-10-29), the field's own survey:
    the string "monogamy" occurs ZERO times in the full text. "cryptograph"
    occurs twice, once in a generic introductory list and once attached to
    CLONING, not to monogamy. Nobody has built on the violation.
  - The closest cryptographic reading in the colloquium is sLOCC entanglement
    swapping (Castellini et al. 2022), verbatim: "enabling applications
    ranging from quantum key distribution to distributed quantum
    computation". Indistinguishability-based, cryptographically relevant,
    but not the monogamy violation.
  - The violation's OWN authors did later publish a cryptographic
    application: Das, Paul & Banerji, arXiv:2412.16992 (2024-12-22),
    "Generalized Teleportation Fidelity and Singlet Fraction...", section
    "A cryptographic resource reduction using generalized singlet fraction".
    I read it. It is a device-independent quantum private query resource
    reduction, replacing an ancilla PARTICLE by an additional DEGREE OF
    FREEDOM. Verbatim from the abstract: "we show that using an additional
    degree of freedom as an ancilla instead of a particle can be
    advantageous in quantum cryptographic protocols." The construction
    (states $\ket{\psi}_{BA_1A_2}$) is DISTINGUISHABLE-particle multi-DoF.
    It is NOT a use of the indistinguishable-regime violation. It is,
    however, the same authors looking for crypto value in this neighbourhood
    and finding it in the ADDRESSABLE direction - a point that cuts for the
    claim's conclusion and against the claim's novelty.

(3) Prior art: the claim's REASONING is textbook background, published and
multiply cited before the violation paper existed. Morris et al. 2020,
verbatim:

  "In systems of identical particles, the usable entanglement is that between
   \emph{modes} [10 refs]. This is because (orthogonal) modes are by
   definition distinguishable systems and so can be addressed individually.
   Note that these modes need not be spatially separated; we only require
   that there exist some degree of freedom (such as momentum or internal
   spin) via which they can be separately addressed."

That is R-01's entire thesis stated as settled background, with ten
citations, in PRX. The oldest of them is the card's own "closest standard
object": Wiseman & Vaccaro, arXiv:quant-ph/0210002, PRL 91, 097902 (2003),
titled - verbatim from arXiv metadata - "The entanglement of indistinguishable
particles shared between two parties", abstract verbatim: "we quantify the
entanglement, $E_P$, between two parties who share an arbitrary pure state of
$N$ indistinguishable particles... the state $\ket{1}\ket{1}$, where both
modes are split between the two parties, has $E_P = 1/2$." A nonzero,
operationally defined, party-shared entanglement for indistinguishable
particles, 2003. Hard kill on novelty independently of everything above.

There IS a published no-go in this exact territory, and it is not R-01:
Das, Paul & Banerji, arXiv:2101.10089, PRA 102, 052401 (2020) - "no unit
fidelity quantum teleportation using indistinguishable particles", restated
in Das's thesis arXiv:2503.08623 verbatim as "unit fidelity quantum
teleportation is unattainable with indistinguishable particles". That is the
real, published, cryptographically relevant limitation of the regime. R-01 is
a weaker and false statement standing next to a stronger true one.

(4) Well-posedness: NOT well posed as written. "Cannot yield ANY cryptographic
asymmetry" quantifies over all primitives with no fixed security model, no
fixed adversary class, no statement of which operations are free. It is
unfalsifiable by exhibition-of-absence and falsifiable only by one
counterexample - which makes it a conjecture, not a result, and makes any
"Survived" verdict on it unearnable in principle. Note that the source paper
itself poses this as an OPEN QUESTION, verbatim: "In particular, for
cryptographic applications... MoE provides security in the distinguishable
scenario. What happens to such applications in the indistinguishable case?
(ii) Can there be a new application of sharability of maximal entanglement
among indistinguishable particles that are not possible for distinguishable
ones?" R-01 restates a published open question as an answer without proving
it.

(5) The addressability/identity distinction is real but does not do the work
claimed. Morris et al. settle it verbatim: addressability belongs to MODES,
and "these modes need not be spatially separated; we only require that there
exist some degree of freedom (such as momentum or internal spin) via which
they can be separately addressed." The PDB violation is built on SPIN and
PATH degrees of freedom at spatial sites $s_1$, $s_2$ - addressable modes
throughout. Once disambiguated, the claim reduces to "you cannot hand a party
a subsystem you cannot label", which is analytic and obstructs nothing,
because modes do the labelling. Kill condition (b) on the card is met as well
as (c); I file under (inconsistent) because the primary-source contradiction
in the kill above is stronger and more specific than either.

UNASKED FINDING, recorded because it bears on the violation's standing: the
two unit concurrences are obtained under MUTUALLY EXCLUSIVE measurement
contexts. Verbatim from arxiv.tex: concurrence is 1 "when Alice and Bob both
measure the particles in spin DoF", and the other concurrence is 1 "when
Alice measures in spin DoF and Bob measures in path DoF". These are two
settings, not two simultaneous marginals of one tripartite state. Any future
card on this path that treats the violation as a co-existing tripartite
resource should be refused at generation.

PROCESS NOTE: the card pairs arXiv:1908.11735 with "the sLOCC/identical-
particle resource framework". Those are two different frameworks by disjoint
author groups (Morris-Yadin-Fadel-Zibold-Treutlein-Adesso; Lo Franco-
Compagno). Both refute the claim, but conflating them weakened the card's
own self-attack.

End of R-01 adversary entry.

--- R-01 VERDICT, MY OWN RECORD (2026-12-21) ---
Verdict accepted: Killed(inconsistent). ROUND 3 CLOSES 0 FOR 2.

CENTRAL CLAIM VERIFIED BY ME, INDEPENDENTLY, from the PDF I downloaded
myself for the R-02 check (arXiv 2102.00780v1, 492,864 bytes). The
adversary's kill is that sLOCC is not a rival framework that might rescue
addressability - it is a CITED INGREDIENT of the violation's own
derivation. Checked:
  line 280: "First, we apply a projector Pi_{s1 s2} on |Psi(2)> as in
            [12, 85], so that Alice and Bob have exactly one particle each"
  line 379: "[12] R. Lo Franco and G. Compagno, Phys. Rev. Lett. 120,
            240403 (2018)."
Reference [12] is the sLOCC paper. The party-localising projector is
applied AS IN sLOCC. CONFIRMED.

WHY THIS KILLS R-01: the claim says the violation is purchased by removing
party-assignability. The paper assigns the subsystems to named parties as
a REQUIRED STEP of the derivation and cites sLOCC while doing it.
Party-assignability is not removed to buy the violation; it is installed in
order to compute it. One counterexample kills an impossibility, and the
counterexample is the primary source the claim is about. My self-attack
path (b) was correct and I had understated it.

SEALED PREDICTION from GEN-03: I expected the adversary to name
arXiv:1908.11735 and the sLOCC framework. It did, and went further. Partial
match.

CORRECTION TO MY OWN CARD, from the adversary: arXiv:1908.11735 is Morris,
Yadin, Fadel, Zibold, Treutlein & Adesso (PRX 10, 041012). I VERIFIED the
author list myself from the arXiv abstract page. It is NOT a Lo Franco
group paper. My card filed it under "the sLOCC/identical-particle resource
framework", conflating two distinct frameworks by disjoint author groups.
Both refute the claim, but the conflation weakened my own self-attack.

ADVERSARY YIELD I DID NOT PLANT:
1. R-01's THESIS IS TEXTBOOK BACKGROUND, published with ten citations
   before the violation paper existed. Morris et al. 2020, verbatim: "In
   systems of identical particles, the usable entanglement is that between
   modes [10 refs]. This is because (orthogonal) modes are by definition
   distinguishable systems and so can be addressed individually. Note that
   these modes need not be spatially separated; we only require that there
   exist some degree of freedom (such as momentum or internal spin) via
   which they can be separately addressed." That is the whole claim, as
   framing, in PRX. Independent hard kill under the novelty directive.
2. R-01 RESTATES A PUBLISHED OPEN QUESTION AS AN ANSWER. The source paper
   asks, verbatim: "for cryptographic applications... MoE provides security
   in the distinguishable scenario. What happens to such applications in
   the indistinguishable case? (ii) Can there be a new application of
   sharability of maximal entanglement among indistinguishable particles
   that are not possible for distinguishable ones?" My card answered a
   question the source poses as open, with no security model, no adversary
   class and no statement of which operations are free.
3. NOT WELL POSED. "Cannot yield ANY cryptographic asymmetry" quantifies
   over all primitives. It is unfalsifiable by exhibition-of-absence and
   falsifiable only by counterexample: a conjecture, and NO "Survived"
   verdict on it is earnable in principle. This should have been caught at
   generation, by /falsify section 0, before an adversary was spent.
4. HONEST NEGATIVE THE ADVERSARY REPORTED AGAINST ITS OWN CASE: no
   published protocol uses THIS violation as a cryptographic resource.
   arXiv:2610.40852, the field's own 2026 colloquium, contains the string
   "monogamy" zero times. So the narrow impossibility is not killed by
   counterexample - it is killed by being false of its target and by prior
   art on its reasoning. I record this because it cuts against the kill
   and the adversary surfaced it anyway.
5. The violation's own authors DID later publish a cryptographic
   application (arXiv:2412.16992, device-independent quantum private query
   resource reduction) - and it is DISTINGUISHABLE-particle multi-DoF, not
   a use of the indistinguishable-regime violation. They looked for crypto
   value here and found it in the addressable direction.

WHERE THE FLOOR ACTUALLY IS, per the adversary - the most useful thing in
this round: there IS a published no-go in this territory, it is not mine,
and it is stronger and true. Das, Paul & Banerji, arXiv:2101.10089, PRA
102, 052401 (2020): no unit fidelity quantum teleportation using
indistinguishable particles. R-01 is a weaker and false statement standing
beside a stronger true one. Any future crypto-floor work in the
indistinguishable regime starts from that theorem, not from addressability.

GENERATION DISCIPLINE, for the next round: Soumya Das's PhD thesis
(arXiv:2503.08623) consolidates this entire construction and would have
PRE-EMPTED BOTH R-00 AND R-01. It must be read before any further card on
this path. Also: the violation's two unit concurrences hold under mutually
exclusive measurement settings, so any future card treating the violation
as a co-existing tripartite resource is to be REFUSED AT GENERATION.

LIMITATIONS THE ADVERSARY DECLARED, recorded as stated: export.arxiv.org
is blocked in this environment (HTTP 403), so the arXiv API was
unavailable; abs/, e-print/ and search/ work via curl. Searching the
literal string "sLOCC" is useless - arXiv's tokenizer folds it into SLOCC
(stochastic LOCC). The published journal versions (PRX 10 041012, PRL 120
240403, PRL 91 097902, PRA 104 010402) are paywalled and were not read;
arXiv e-prints and arXiv citation metadata were used instead, so
page-level wording in the journal versions is UNVERIFIED.
