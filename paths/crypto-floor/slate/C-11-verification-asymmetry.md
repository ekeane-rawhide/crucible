# C-11: distribution-free verification asymmetry (row 12 candidate)

- **Claim**: There is an asymmetry not in the map: the attacker's
  inability to RECOGNISE success. A scheme in which every wrong key yields
  a plausible plaintext denies the attacker a success signal, so brute
  force - and therefore any unbounded search, AI included - gains nothing
  even when it enumerates the whole keyspace. The claim is that this can
  be made DISTRIBUTION-FREE, i.e. without the encrypting party needing to
  know or model the plaintext distribution.
- **Mechanism / axioms**: Security normally bounds the attacker's ability
  to compute the plaintext. This bounds its ability to know it has
  computed the plaintext. Those are different quantities: the second can
  be small when the first is not. Against a search process, a missing
  success signal is as good as a hard problem, because search without an
  oracle is enumeration without a halting criterion.
- **Observable**: Attacker advantage in selecting the true plaintext from
  the set of decryptions under all candidate keys, measured on plaintext
  corpora the scheme did not generate (real text, real records), with the
  encoder given NO knowledge of the corpus distribution.
- **Prediction**: If distribution-freeness is achievable, advantage stays
  at 1/(number of plausible candidates) independent of the corpus. The
  competing prediction, which I expect to win, is that advantage rises to
  ~1 as soon as the corpus has structure the encoder did not model.
  Threshold-free: two models, report which wins.
- **Kill condition**: Distribution-freeness is impossible - any such
  scheme needs an encoder matched to the plaintext distribution, so the
  asymmetry is really "defender knows the message distribution and the
  attacker does not", which is a known assumption and not a new row; OR
  real-corpus structure defeats it; OR it is subsumed by honey encryption.
- **Data origin**: Independent - public plaintext corpora, not generated
  by the scheme.
- **Strongest incumbent**: AES-256 with a high-entropy key, which needs no
  distribution model at all. Note the honest comparison: this asymmetry
  only matters when the key is LOW entropy, which is a narrower problem
  than the brief asks about.
- **Closest standard object**: Honey encryption, Juels & Ristenpart,
  EUROCRYPT 2014 (ePrint 2014/155) - decryption under any wrong key yields
  fake but plausible plaintext, via a distribution-transforming encoder.
  THE IDEA IS THEIRS. The published limitation is exactly the point in
  dispute: it is hard to apply where the plaintext space is large or the
  distribution unknown, and it is vulnerable if the probability is
  miscalculated. So the claim here is the residue after their limitation,
  and the likely verdict is that the residue is empty.
- **Sealed adversary prediction**: in LEDGER.md.
- **Status**: slate
