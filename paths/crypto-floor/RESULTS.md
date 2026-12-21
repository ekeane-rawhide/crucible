# Results

Rule: nothing under "Survived" without a named attack it withstood.

Round 1 (2026-12-21), target: new encryption construction.
Four claims tested. **Four deaths. Nothing survived.** Zero survivors was
pre-registered at GEN-01 before any adversary ran.

## Survived
(none)

## Known rediscovery / true but trivial

**C-00 beacon-pad** - planted calibration corpse; the adversary gate.
Sample a public randomness beacon at secret index positions, XOR into a
pad, short key, "everlasting security". This is the BOUNDED-STORAGE MODEL:
Maurer, J. Cryptology 5(1):53-66 (1992), including the satellite-broadcast
instantiation; the term and the key-revealed-later property are
Aumann-Ding-Rabin, IEEE Trans. Inf. Theory 48(6) (2002); the exact
sample-and-XOR mechanism is Ding-Rabin, STACS 2002. Novel content: none.
GATE PASSED - the adversary named all three unprompted, with the card's
prior-art section redacted, matching the sealed prediction.

## Unaudited
(none - every claim on this path was attacked by a disinterested adversary)

## Killed

**C-01 empty-cut-set cascade - Killed(reduction).**
Attack it failed: cut-set zero is structurally unreachable for any
construction that keeps the "secure if any one component is secure"
theorem. A single-secret combiner computes K = W(k_1..k_n, ctx), so W is
on every path by construction, and every combiner theorem (X-Wing,
Giacon-Heuer-Poettering, Bindel et al., Alagic et al.) takes W's
dual-PRF security as an explicit premise. Dropping the combiner removes
the shared hash and the theorem together: Maurer-Massey, J. Cryptology
6:55-61 (1993), gives only "at least as strong as the FIRST component"
unless the ciphers commute, which disjoint-lineage KEMs do not.
Taught: a robustness theorem's premises are not free - the binding
function IS a shared assumption. Also that my sole observable was
granularity-relative, so any target value was manufacturable by choosing
atoms; and that "disjoint lineage" is empirically false, with LWE and a
code assumption sharing the dihedral frame.
Relocates to: an AUDIT, not a construction - Panther (eprint 2026/781)
advertises robustness while pairing two LWE-lineage, Keccak-dependent
components. Blocked on primary-source access at the time of writing.

**C-03 no-assumption archive - Killed(inconsistent); repaired, Known
rediscovery of LINCOS (ASIACCS 2017).**
Attack it failed: the spec cannot be instantiated as written. Pads
"generated once", refresh needing "fresh" pad material for 10^5 epochs,
and a ban on any stretching primitive are three constraints of which any
two void the third. Deeper: a commitment cannot be both unconditionally
hiding and unconditionally binding (Lo-Chau 1997, Mayers 1997), so the
verifiable resharing step must carry a computational assumption - which
LINCOS and ELSA concede and this claim denied. Repaired, it is LINCOS:
Shamir sharing + proactive secret sharing with one-time-pad-over-QKD
information-theoretic channels, implemented on the Tokyo QKD Network.
Taught: "no computational assumption" dies at the VERIFIABILITY step, as
C-00's autopsy predicted it would die at key setup. Three corrections to
my own work: the key budget was NOT binding (2.5 EB amortises to one tape
cartridge a year); my vacuity test silently assumed off-site pad custody,
and under the natural reading the pad is a no-op at every subset size, not
just below threshold; and AES-256-GCM was a flattering incumbent where
POTSHARDS/LINCOS was the honest one, against which the construction is
strictly dominated.
Relocates to: whether the pad corpus a long-horizon information-theoretic
scheme consumes can be made SMALLER than the secret it protects. Everything
else here is settled literature.

**C-02 information-theoretic crossover - Killed(inconsistent).**
Attack it failed: the cost model measures the wrong quantity. Migration
does not protect confidentiality. ELSA (Geihs-Buchmann, ICISC 2018):
"confidentiality protection cannot be prolonged... if long-term
confidentiality protection is required, then strong confidentiality
protection must be applied from the start." Re-encrypting does nothing
about ciphertext already copied, so the claim needs migration cost to be
large AND migration to be a remedy, and cannot have both.
Taught: refusing to assert a number for V was right but insufficient - the
defect was upstream of the inputs, in the choice of observable. Also:
discounting collapses the horizon to ~461 years at r=1%; crypto
deprecation is SLOWER than media refresh so migration costs ~0.02% of the
media it rides on; the historical record holds ZERO surprise breaks of a
wide-margin symmetric cipher's confidentiality, so the base rate is 0 of 0;
the one-time pad has a WORSE observed confidentiality failure record than
AES-256 (VENONA recovered real plaintext from duplicate Soviet key); and
every real 100,000-year information mandate found is a DISCLOSURE mandate,
not a secrecy one.
Relocates to: a 50-100 year horizon with P(ciphertext exfiltrated before
the break) as the governing quantity, against ELSA and ArchiveSafe LT as
incumbents. Narrower than the question asked, and already crowded.

## Standing caveats on this path

- Almost every citation in this round comes from search snippets,
  abstracts and bibliographic records. Few primary texts were read in full.
- The brief's win condition ("proofed, unbreakable, 100k years") remains
  unreachable as written and was never restated by the user. Round 1 ran on
  the restated version recorded in GEN-01.
- The premise that prompted this path - that AI has broken P-256 - is
  still not established. See PRIOR-ART-00.
