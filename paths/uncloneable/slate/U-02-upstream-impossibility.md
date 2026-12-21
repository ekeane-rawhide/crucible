# U-02: the uncloneable asymmetry cannot move upstream

- **Claim**: The monogamy asymmetry cannot be used to establish a shared
  key between parties with no prior secret - not as an engineering gap but
  because the primitive's security statement is strictly weaker than what
  key establishment needs. Stated as an impossibility, so that it is
  falsified by exhibiting one protocol.
- **Mechanism / axioms**: Uncloneable encryption bounds the probability
  that TWO non-communicating adversaries BOTH decrypt. Key establishment
  requires bounding the probability that ONE adversary learns anything.
  The second is not implied by the first: a scheme in which a single
  adversary always succeeds, but two never both succeed, satisfies
  uncloneability and provides no confidentiality. Therefore the asymmetry
  cannot be the sole basis for key establishment.
- **Observable**: Exhibit or rule out a protocol. The decisive object is a
  counterexample scheme - uncloneable by the published definition, and
  readable by a single adversary. If such a scheme exists, the implication
  fails and the claim is established; if every uncloneable scheme is also
  single-adversary secure, the claim is false.
- **Prediction**: A separating example exists and can be written down
  without quantum hardware, since it is a definitional separation rather
  than a physical one. Expected form: a scheme that publishes the key and
  relies on monogamy alone.
- **Kill condition**: Uncloneable encryption as published is shown to
  IMPLY single-adversary semantic security (in which case the separation
  is vacuous); OR a key-establishment protocol from monogamy alone already
  exists in the literature; OR device-independent QKD already is that
  protocol, in which case this is a rediscovery - TFKW13's own title
  mentions device-independent quantum cryptography, so this is the
  likeliest death.
- **Data origin**: Independent (definitions as published).
- **Strongest incumbent**: Device-independent QKD, whose security is
  proved via precisely this monogamy game. If DIQKD already converts
  monogamy into key establishment, the claim is dead and the honest
  statement is that the asymmetry moved upstream in 2013.
- **Closest standard object**: TFKW13, "A monogamy-of-entanglement game
  with applications to device-independent quantum cryptography".
  The title alone is a serious threat to this claim and must be read, not
  guessed at.
- **Sealed adversary prediction**: in LEDGER.md.
- **Status**: slate
