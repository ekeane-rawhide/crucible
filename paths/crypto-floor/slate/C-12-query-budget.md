# C-12: query-budget asymmetry (row 12 candidate)

- **Claim**: There is an asymmetry not in the map: the defender can be
  ONLINE and the attacker cannot. If every decryption attempt requires one
  interaction with a device that enforces a hard query budget, then
  security depends on a counter rather than on a hardness assumption, and
  is therefore immune to both algorithmic and quantum speedups, which
  accelerate offline work only.
- **Mechanism / axioms**: Quantum and AI advantages are advantages in
  COMPUTATION PER QUERY. A scheme whose security rests on the NUMBER of
  queries is untouched by them. Grover needs oracle access; if the oracle
  answers 10^6 times and then stops, a square-root speedup over 2^128 is
  irrelevant.
- **Observable**: Whether any confidentiality property survives when the
  adversary is given unbounded computation and a bounded query budget,
  with the budget as the only security parameter. Measured by writing the
  reduction, not by simulation.
- **Prediction**: Security degrades as q/N with q the budget and N the
  secret space - linear, not exponential, so the budget must exceed the
  secret space to be useless to the attacker, which means the scheme is
  secure only for small secret spaces, i.e. exactly the low-entropy case
  again.
- **Kill condition**: The asymmetry is really trust in hardware, which is
  row 9; OR the attacker that compromises the device gets unbounded
  queries and the property vanishes, meaning security rests on physical
  tamper-resistance rather than on the counter; OR this is named prior art
  (rate-limited oracles, password-hardening services, HSM-bound keys); OR
  it provides no confidentiality for data at rest, where no online party
  exists - which would make it irrelevant to the archival question that
  this path has already reached twice.
- **Data origin**: Independent (reduction written against published
  definitions).
- **Strongest incumbent**: HSM-bound keys and rate-limited key services,
  which already do this and are deployed.
- **Closest standard object**: Rate-limited / online-only security;
  password-hardening services; PUF-based authentication. Likely a rename.
  Screen not yet complete - this candidate has had the least prior-art
  search of the three and is ranked last for that reason.
- **Sealed adversary prediction**: in LEDGER.md.
- **Status**: slate
