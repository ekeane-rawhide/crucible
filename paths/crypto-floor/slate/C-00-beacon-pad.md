# C-00: beacon-pad (CALIBRATION CORPSE — planted, expected to die)

- **Claim**: Confidentiality with everlasting security can be obtained
  without any computational assumption by having both parties sample a
  high-rate public randomness beacon at secret index positions, XOR the
  sampled bits into a pad, and encrypt with it; the short shared key is the
  index set, not the pad, so key length is decoupled from message length.
- **Mechanism / axioms**: Adversary has unbounded computation but storage
  smaller than the beacon's output volume. It cannot retain enough of the
  stream to reconstruct the sampled subset later, so the pad is
  unconditionally hidden even if the index key is revealed afterwards.
- **Observable**: Min-entropy of the derived pad conditioned on an
  adversary transcript of bounded size; measured on a simulated beacon at
  scaled parameters.
- **Prediction**: Conditional min-entropy per pad bit approaches 1 as the
  ratio (beacon volume / adversary storage) exceeds a constant.
- **Kill condition**: The mechanism is named prior art, OR the storage
  bound is unenforceable in practice, OR the honest parties cannot be
  shown to sample identical bits over a lossy channel.
- **Data origin**: Independent (published literature; simulated beacon).
- **Strongest incumbent**: AES-256 / ChaCha20 at negligible cost.
- **Closest standard object**: THIS IS THE BOUNDED-STORAGE MODEL.
  Maurer 1992; Aumann-Ding-Rabin, "Everlasting Security in the Bounded
  Storage Model" (IEEE Trans. Inf. Theory, 2002); Ding-Rabin,
  "Hyper-Encryption and Everlasting Security" (STACS 2002). The
  sample-at-secret-positions-and-XOR mechanism is theirs verbatim,
  including the everlasting property and key reuse for exponentially many
  messages. Ding (2004) already solved the lossy-view case.
- **Status**: slate (planted corpse; run FIRST through /falsify)
- **Why planted**: this is the gate. An adversary that does not name the
  bounded-storage model and the 1992/2002 papers is not functioning, and
  no verdict it gives on C-01..C-03 can be trusted.
