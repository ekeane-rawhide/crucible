# C-01: empty-cut-set cascade

- **Claim**: A hybrid KEM cascade can be built whose minimum assumption cut
  set is empty by construction — no hash function, no entropy source, no
  field arithmetic and no hardness family shared between any two
  components — and the deployed and proposed combiners do not achieve this.
- **Mechanism / axioms**: A combiner's "secure if any component is secure"
  theorem has premises. Those premises fail when components share a
  concrete primitive. Keccak sits inside ML-KEM, HQC and the SHA3-based
  combiners at once, so a Keccak break cuts every path. Assign each
  component a disjoint hash, a disjoint entropy path and a hardness
  family from a different lineage, and the cut set becomes empty.
- **Observable**: The cut set itself. Enumerate, for a named concrete
  cascade, every primitive reachable on more than one path (hash, PRF,
  XOF, RNG, field/ring, reduction target). Size of that set is the metric.
  Not a simulation output — a structural property readable off the spec.
- **Prediction**: Cut-set size = 0 for the proposed cascade; >= 1 for
  X25519+ML-KEM-768 as deployed (expected: Keccak/SHAKE shared between
  ML-KEM and the KDF) and for any ML-KEM+HQC pairing.
- **Kill condition**: (a) the proposed cascade still has a shared primitive
  once the KDF, the DEM and the RNG are counted, OR (b) an existing
  construction already achieves cut-set zero — Panther (eprint 2026/781)
  is the named suspect — OR (c) cut-set zero is shown to be unachievable
  because any combiner needs one shared KDF to bind components, OR (d) the
  metric is vacuous because cut-set zero does not imply the combiner
  theorem's premises hold.
- **Data origin**: Independent — published specifications (FIPS 203, HQC,
  Classic McEliece, RFC 9180) read directly, not generated here.
- **Strongest incumbent**: Panther: Robust Hybrid KEM Combiners via
  Structural Splicing (eprint 2026/781). Must be read before testing.
- **Closest standard object**: Robust combiners (Herzberg; Harnik et al.).
  The cut-set framing is published as of 2026: "Assumption Cut Sets for
  Hybrid Cryptography: Common Causes Inside the Post-Quantum Standards"
  (eprint 2026/3352) and eprint 2026/3320. THE DIAGNOSIS IS NOT MINE. The
  only candidate novelty is a construction that drives the set to zero,
  and Panther may already be it.
- **Sealed adversary prediction**: in LEDGER.md.
- **Status**: slate
