# Results

Rule: nothing under "Survived" without a named attack it withstood.

## Survived
## Known rediscovery / true but trivial
## Unaudited
## Killed

Round 1 (2026-12-21). Three claims tested. **Three deaths. Nothing
survived.** Path CLOSED.

## Survived
(none)

## Known rediscovery / true but trivial

**U-01 monogamy is a distinct asymmetry** - Known rediscovery. The
distinction is real but is stated in print in almost the claim's own
words: Poremba, Ragavan, Vaikuntanathan, "Cloning Games, Black Holes and
Cryptography" (arXiv:2411.04730), whose introduction spells out that
unclonable encryption needs guarantees "much stronger than those implied
by the no-cloning theorem" and names the gap attack.
Worse for the claim, the relationship is a CONTAINMENT, not an
independent axis: PRV recast cloning games as a restricted monogamy game
and show approximate no-cloning "emerges as a special case". So the honest
edit to ASYMMETRIES.md is to RENAME row 5, not to add row 12.
My own evidence argued against me. The quoted game value
1/2 + 1/(2*sqrt(2)) is ALGEBRAICALLY IDENTICAL to the optimal
phase-covariant cloning fidelity 1/2 + 1/sqrt(8); both are cos^2(pi/8) =
0.8535533905932737. At n=1 the distinction is invisible. I also called
2^-n "random guessing" when it is the collusive floor (independent
guessing is 4^-n), described a tight bound as "weaker", and quoted the
generic MoE value as the primitive's rate when the relevant restricted
game value is UNKNOWN, pinned to about [0.71^n, 0.85^n].

## Unaudited
(none)

## Killed

**U-00 uncloneable key exchange - Killed(reduction).** Planted corpse and
gate; GATE PASSED. The key is an input, not an output: Definition 8 makes
K an input set with a key distribution, Definition 10 indexes decryption
by k, and Figure 2's caption reads "A informs B and C of the key, k."
Verified by reading the v3 full text directly. Two category errors:
uncloneability is a property of a ciphertext GIVEN a key, and cloning is
not interception - a single Eve keeps the whole ciphertext.
Also: ~1.5e5 bits of pre-shared key and 384 qubits PER PLAINTEXT BIT at
128-bit security, ~1e5x worse than the one-time pad; one-shot, so no
eavesdropping detection and no abort, where QKD is strictly stronger; and
Ananth & Kaleoglu show private-key unclonable encryption IMPLIES
post-quantum one-way functions, so the dependency runs the wrong way for
escaping computational assumptions.

**U-02 the asymmetry cannot move upstream - Killed(bug).** The claim's
central implication is backwards. In the cloning game the adversary holds
the ciphertext WITHOUT the key, so a keyless adversary recovering the
message can copy its classical output into both registers and win with the
same probability - therefore uncloneability DOES bound the single
adversary. Broadbent-Lord Theorem 12 states the implication outright, and
the published primitive conjoins indistinguishable security anyway.
And the impossibility is simply false: monogamy moved upstream in 2013
(TFKW13 - "BB84 is one-sided device independent") and was generalised in
2023 (Cervero-Martin & Tomamichel, arXiv:2312.04079 - "Based solely on the
monogamy-of-entanglement property, we provide a simple proof of
information theoretic security of our protocol", robust to ~2.2%
depolarizing noise). Both verified from the abstracts directly.

## Standing caveat

The lead this path was opened on, arXiv 2603.08916, has been corrected
twice in nine months and is unrefereed, with three independent concurrent
proofs obtaining a tighter bound. None of that was the reason it failed
here; it failed for a definitional reason no engineering fixes.
