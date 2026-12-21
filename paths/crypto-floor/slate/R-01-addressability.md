# R-01: addressability is a precondition for any cryptographic asymmetry

- **Claim** (stated as an impossibility, so one counterexample falsifies
  it): the monogamy violation available for indistinguishable particles
  cannot yield any cryptographic asymmetry, because it is purchased by
  removing exactly the property cryptography requires - the ability to
  address a particle, and therefore to assign it to a party.
- **Mechanism / axioms**: Every cryptographic asymmetry in the map is a
  statement about what DIFFERENT PARTIES can do: Alice holds this, Eve
  does not. That presupposes a partition of the system into addressable
  subsystems. The published violation holds in systems "where each
  particle cannot be addressed individually". A resource that exists only
  when parties cannot be told apart cannot be allocated between parties,
  so it cannot found a primitive, however large the violation.
- **Observable**: Exhibit or rule out a primitive. The decisive object is
  a protocol in which the indistinguishable-regime violation does work
  that an addressable-mode scheme cannot do. Note that QKD with photons
  already uses indistinguishable BOSONS while addressing MODES (time bin,
  polarization, path) - so the claim must be about particle
  addressability, not about whether the particles are identical, and that
  distinction is where it most likely dies or survives.
- **Prediction**: no such protocol exists, and the reason is structural
  rather than technological. Competing prediction: sLOCC-style frameworks
  (spatially localized operations and classical communication) already
  recover an addressable partition for identical particles, in which case
  the impossibility is false.
- **Kill condition**: (a) a protocol exists that uses the violation,
  e.g. in the identical-particle entanglement-as-resource literature;
  (b) the addressability/identity distinction collapses the claim into the
  trivial observation that you cannot give a party something you cannot
  point at; (c) the claim is already published as a no-go.
- **Data origin**: Independent (published definitions and protocols).
- **Strongest incumbent**: Ordinary mode-addressed QKD, which already uses
  identical photons and needs none of this.
- **Closest standard object**: The superselection-rule literature on
  operationally accessible entanglement (Wiseman & Vaccaro), and the
  sLOCC/identical-particle resource framework (e.g. arXiv:1908.11735,
  "Entanglement between identical particles is a useful and consistent
  resource"). THAT TITLE ALONE IS A SERIOUS THREAT and must be read.
- **Sealed adversary prediction**: in LEDGER.md.
- **Status**: slate
