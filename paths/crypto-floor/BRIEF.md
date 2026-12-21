# Brief: crypto-floor

Status: DRAFT. Awaiting user decision on the open questions at the bottom.
The win condition as first stated is not reachable as written; see "Win
condition problem".

- **Domain**: Cryptography — the security margin of deployed public-key and
  post-quantum primitives, in the wake of the December 2026 AI-lab
  cryptanalysis disclosures. Adjacent domains invited for mechanism ideas
  (lattice geometry, algebraic number theory, physics of measurement,
  information theory), but every claim must land as a statement about a
  concrete cryptosystem with a concrete attack cost.

- **Incumbent to beat**: as deployed today —
  - Key agreement / signatures in transit: P-256 ECDH/ECDSA, X25519,
    Ed25519, RSA-2048/3072; hybrid X25519+ML-KEM-768 increasingly deployed.
  - Post-quantum standards: ML-KEM (FIPS 203), ML-DSA (FIPS 204),
    SLH-DSA (FIPS 205).
  - Symmetric: AES-256, ChaCha20-Poly1305, SHA-2/SHA-3. No credible
    public attack; these are the realistic security floor right now.
  - Information-theoretic baseline: one-time pad + authenticated key
    distribution. Already unconditionally secure; the hard part is keys.

- **Data available** (and is it independent of any model?): Independent and
  plentiful, which is unusual and good. Cryptanalysis is one of the few
  domains where falsification is objective and cheap: either the key is
  recovered or it is not.
  - Public key sets and challenge instances (RSA challenge moduli, standard
    curve parameters, SVP/LWE challenge lattices).
  - Reference implementations and known-answer test vectors for every
    primitive named above.
  - Published attack-cost estimates to beat (lattice estimator, best known
    GNFS/rho costs, published logical-qubit counts).
  - Local compute only: scaled-down parameter sets, where a claimed
    structural weakness must show up before anyone believes it at full size.
  NOTE: "instinct-born" as the user put it applies to where the *hypotheses*
  come from, not to the data. Data must stay model-independent.

- **What a win means** (numbers, horizon, cost assumptions): UNRESOLVED.
  Stated goal was "proofed, unbreakable encryption, at least 100k years to
  beat". See below.

- **Win condition problem** (read before anything else):
  1. Unconditional security proofs for practical encryption do not exist and
     cannot be produced without separating P from NP. Every deployed
     primitive rests on unproven hardness assumptions. A proof of
     unbreakability for a public-key scheme would be a resolution of a
     major open problem in complexity theory, not a Crucible-sized result.
  2. Encryption that is provably unbreakable already exists: the one-time
     pad. It is unconditionally secure and has been since 1949. The open
     problem is not the cipher, it is distributing and authenticating keys
     as long as the traffic. So "invent unbreakable encryption" is either
     solved or impossible depending on which half is meant.
  3. "100k years to beat" is a cost estimate against *known* attacks under
     *assumed* hardware, not a proof. AES-256 already clears it by a wide
     margin against every published attack. Any such number is conditional
     and can be invalidated by a better algorithm, which is exactly what
     the December 2026 disclosures are about.
  Therefore a win must be restated as something falsifiable. Candidates in
  the open questions below.

- **Constraints**: Local CPU only, no GPU cluster, no quantum hardware.
  Session-scale compute. This rules out full-parameter attacks and rules in
  scaled-down structural tests, cost-model audits and replication of
  published estimates.

- **Feasibility check**: Accessible: yes, all primary material is public.
  Large enough to separate a real effect from a trivial control: yes for
  scaled-down structural claims and for cost-model audits; no for anything
  requiring attacks at deployed parameters. A claim whose only test is
  "run it at full size" is not testable here and must be rejected at the
  screen, not after a failed run.

## Open questions for the user

1. Which target? (a) audit the current threat claims — does the public
   evidence support any break of P-256 or of ML-KEM; (b) hunt for a
   structural weakness ourselves in a named primitive; (c) attack the key
   distribution problem, i.e. push the one-time-pad floor toward something
   usable; (d) design and then try to kill a new construction.
2. Restated win condition — concrete suggestion: a claim counts as a win
   only if it changes a published attack-cost estimate for a named
   primitive by a stated factor, or exhibits a distinguisher at scaled
   parameters that extrapolates, with the extrapolation itself stated as a
   kill condition.
3. Is "beat all current encryption" meant as defence (build something
   stronger) or offence (show the standards are weaker than believed)?
