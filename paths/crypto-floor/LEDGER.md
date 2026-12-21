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
