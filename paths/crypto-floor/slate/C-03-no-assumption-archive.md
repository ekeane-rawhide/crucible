# C-03: no-assumption archive (the construction to break)

- **Claim**: The following concrete construction provides confidentiality
  for archival data with NO computational assumption anywhere on the
  confidentiality path, against an adversary with unbounded computation
  who controls fewer than k of n custodians.

- **Construction (the thing the adversary attacks)**:
  1. Secret S of L bytes. Split into n shares by information-theoretic
     k-of-n threshold sharing (Shamir over a prime field, or XOR sharing
     for k=n). No stretching: total share material is n*L.
  2. Each share is held by a separate custodian and padded with material
     from a DISTINCT physical entropy source, one per custodian, generated
     once and transported offline. Pad length = share length. No key
     derivation function anywhere: pad bytes are consumed raw, never
     expanded.
  3. Integrity by one-time Wegman-Carter authentication with a
     polynomial hash over a prime field and a fresh one-time key per
     share per epoch, drawn from the same raw pad material.
  4. Proactive refresh each epoch: custodians re-randomize shares using
     fresh raw pad material, so an adversary must compromise k custodians
     within one epoch rather than over the archive's lifetime.
  - Explicitly FORBIDDEN in the spec: any PRG, PRF, XOF, hash-based KDF,
    stream cipher or block cipher on the confidentiality path. If one is
    needed to make the scheme work, the claim is dead.

- **Mechanism / axioms**: Threshold sharing gives zero information below k
  shares; a raw pad gives perfect secrecy per Shannon; Wegman-Carter with
  one-time keys gives information-theoretic authentication with forgery
  probability bounded by the field size. Composition of three
  unconditional components, with no computational glue.

- **Observable**: Not a simulation score. Two structural audits plus one
  statistical check: (i) an assumption audit — enumerate every primitive
  actually invoked by a working implementation and flag any that is
  computational; (ii) a key-budget audit — total raw pad bytes consumed
  per byte archived per epoch; (iii) statistical tests on the pad
  consumption path to confirm no bytes are reused across shares or epochs.

- **Prediction**: (i) assumption audit returns zero computational
  primitives on the confidentiality path; (ii) pad consumption =
  n*(L + c) bytes per epoch with c the authentication key per share, so
  cost is linear in n*L per epoch and the 100k-year budget is
  n*L*epochs — a number to compute, not assert; (iii) no reuse detected.

- **Kill condition** (any one kills it):
  (a) The adversary names a computational assumption that the working
      implementation cannot remove — most likely candidates: the entropy
      source is really a PRG, the share refresh needs a PRG to avoid
      consuming fresh pad, or the field arithmetic needs a hash.
  (b) The construction is a rename of proactive secret sharing (Herzberg,
      Jarecki, Krawczyk, Yung 1995) composed with a one-time pad, with no
      new property. THIS IS THE LIKELY DEATH.
  (c) Per-epoch pad consumption grows such that the 100k-year key budget
      exceeds any feasible transport, i.e. the claim is true and useless.
  (d) The unconditional confidentiality claim holds only against a passive
      adversary, and the stated threat model quietly excludes the attacks
      that matter for an archive (custodian collusion over time, traffic
      analysis, availability).
  (e) Any pad byte is reused, which collapses it to a two-time pad.

- **Data origin**: Independent of the hypothesis. The audits read a working
  implementation; the statistical check runs on its output. The claim is
  structural, so it cannot be validated by data the construction itself
  generates — and no simulation of the scheme counts as evidence for it.

- **Strongest incumbent**: AES-256-GCM on each share, which costs no pad
  material at all, needs no courier, and has no published attack. The
  construction must justify its cost against that, not against a strawman.

- **Closest standard object**: Proactive secret sharing (Herzberg et al.
  1995); long-term archival via proactively secret-shared datastores;
  Shamir 1979; Wegman-Carter 1981. Every component is 1979-1995 work. The
  only candidate novelty is the no-computational-primitive composition
  constraint, and that may itself be standard practice in the ITS
  literature.

- **Sealed adversary prediction**: in LEDGER.md.
- **Status**: slate
