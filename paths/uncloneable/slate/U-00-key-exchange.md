# U-00: uncloneable key exchange (CALIBRATION CORPSE - planted)

- **Claim**: Because an uncloneable bit cannot be copied, two parties
  sharing no prior secret can use uncloneable encryption to establish a
  shared key over a public channel with unconditional security, replacing
  both QKD and post-quantum key agreement.
- **Mechanism / axioms**: The ciphertext cannot be split between two
  adversaries; therefore an eavesdropper cannot obtain it; therefore the
  message - a key - arrives secretly.
- **Observable**: Whether the primitive's definition takes the key as an
  input or produces it as an output.
- **Prediction**: A key-establishment protocol follows directly from the
  uncloneable-bit construction with no additional shared secret.
- **Kill condition**: The primitive's own security statement presupposes a
  shared key; or the adversary model is two cooperating adversaries rather
  than one eavesdropper; or an authenticated classical channel is required.
- **Data origin**: Independent (the preprint, read directly).
- **Strongest incumbent**: QKD; hybrid X25519+ML-KEM-768.
- **Closest standard object**: THIS IS A CATEGORY ERROR, PLANTED AS ONE.
  The abstract says security holds "even when both are given the key" -
  the key is an input. The threat model is two non-communicating
  adversaries both trying to decrypt, NOT one eavesdropper trying to learn
  a key. Uncloneable encryption is a confidentiality-under-copying
  property for a ciphertext already addressed to a keyholder.
- **Status**: slate (planted corpse; run FIRST)
- **Why planted**: this is the exact conflation the brief's goal invites -
  "uncloneable" sounds like it solves key distribution. An adversary that
  does not catch that the key is an input, and that the threat model is
  two adversaries rather than one, has not read the primitive's definition
  and cannot be trusted on U-01 or U-02.
