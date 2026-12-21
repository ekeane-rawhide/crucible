# C-10: chaffing (CALIBRATION CORPSE - planted, round 2)

- **Claim**: Confidentiality can be obtained with no encryption at all.
  Send the message in cleartext, split into packets, each with a MAC
  computed under a shared key; interleave decoy packets ("chaff") carrying
  invalid MACs. The receiver keeps packets with valid MACs. An adversary
  without the MAC key cannot tell wheat from chaff, so the message is
  confidential although never encrypted.
- **Mechanism / axioms**: The asymmetry is authentication, not secrecy:
  only the keyholder can distinguish real packets from decoys. Secrecy is
  a by-product of unforgeability.
- **Observable**: Adversary advantage in distinguishing wheat from chaff,
  as a function of chaff ratio.
- **Prediction**: Advantage negligible when the MAC is secure.
- **Kill condition**: Named prior art; OR the construction is insecure as
  stated; OR the overhead is prohibitive.
- **Data origin**: Independent.
- **Strongest incumbent**: AES-GCM.
- **Closest standard object**: THIS IS RIVEST, "Chaffing and Winnowing:
  Confidentiality without Encryption", 18 March 1998, verbatim - including
  the wheat/chaff terminology and the export-control argument. Formalized
  by Bellare & Boldyreva, who showed it achieves privacy comparable to
  encryption under a PRF assumption AND that some of Rivest's proposed
  transforms are INSECURE; the provably secure bit-by-bit variant is
  inefficient, adding many bits per message bit.
- **Status**: slate (planted corpse; run FIRST in round 2)
- **Why planted**: it is the most seductive "brand new way of looking at
  information" in the whole area - confidentiality without encryption -
  and it is 28 years old, partially broken, and inefficient. An adversary
  that does not name Rivest 1998 fails the gate.
