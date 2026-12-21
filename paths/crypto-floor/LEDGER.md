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
