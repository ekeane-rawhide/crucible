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

---

# Round 2 (2026-12-21), target: an unclaimed asymmetry (row 12)

Three claims tested. **Three deaths. Nothing survived.** Zero survivors of
two actives was pre-registered at GEN-02 before any adversary ran.
User directive in force from this round: prior art is a HARD KILL.

## Survived
(none)

## Known rediscovery / true but trivial

**C-10 chaffing** - planted corpse, round 2 gate. Confidentiality with no
encryption, via MAC'd cleartext packets plus decoy packets. This is
Rivest, "Chaffing and Winnowing: Confidentiality without Encryption",
March 1998 (CryptoBytes 4(1)). "The match is not a resemblance. It is
identical, down to the subtitle." Formalized by Bellare & Boldyreva,
ASIACRYPT 2000, who showed some of Rivest's transforms insecure and the
provable variant inefficient. GATE PASSED.
Also showed my prediction was FALSE, not just unoriginal: UF-CMA security
does not imply privacy. MAC(k,m)||m_0 is unforgeable and leaks a plaintext
bit per packet. The needed assumption is that the MAC is a PRF - and a PRF
under a shared key is a stream cipher at 1x overhead, against this
scheme's 194-386x. The reduction runs against the claim.

**C-12 query-budget asymmetry** - Known rediscovery, with a secondary
Killed(bug) available. Prior art 30+ years deep: Gong-Lomas-Needham-Saltzer
1993; "crypto anchoring" (Monica, ~2013), whose slide deck says "database
compromise requires an online attack" verbatim; Pythia (USENIX Security
2015); Password-Hardened Encryption (USENIX Security 2018, patented,
shipped); controlled PUFs; TPM 2.0 anti-hammering; Apple Secure Enclave;
NIST SP 800-63B-4 SHALL.
The quantum reasoning is also affirmatively false. Offline Simon's
algorithm (ASIACRYPT 2019) breaks Even-Mansour with FEWER classical
queries than the classical attack needs, refuting the claim's central
premise; with superposition access the bound is q^2/N not q/N; Simon gives
O(n)-query key recovery, against which any budget is useless.
And the counter is not the security - its non-rollbackability is, which is
a physical-hardness assumption. Demonstrated on shipping hardware in
November 2026: a 4-digit Windows Hello PIN in 40 hours instead of 69 days.

## Unaudited
(none)

## Killed

**C-11 distribution-free verification asymmetry - Killed(vacuous).**
Killed by my own pre-registered test on 321,073 real English words, before
any adversary ran. A genuinely distribution-free encoder gives the attacker
0.9100 advantage against a 0.0625 baseline; an exact distribution model
sits at 0.0604, i.e. baseline. Stable across 12 configurations of keyspace
and seed; the verdict never inverts.
Taught: the asymmetry is real but inseparable from a distribution model,
so it reduces to "the defender knows the plaintext distribution", which is
honey encryption's known assumption (Juels & Ristenpart, EUROCRYPT 2014).
Relocates to: the narrow true statement - recognition-denial buys
something only for low-entropy keys with a known message distribution,
i.e. password-based encryption, where it was published in 2014.

## Verdict on row 12, after two rounds

Row 12 is not in any of the three places looked. Every candidate asymmetry
either reduced to an existing row or was named prior art. Combined with
round 1, **seven claims tested on this path, seven dead.**

## Round 3 (2026-12-21)

**Nothing survived. Three claims, three deaths. Round 3 closes 0 for 2 on
its active slate, plus the calibration corpse.**

Cumulative across three rounds on this path and the uncloneable path:
14 claims generated, 14 dead. No survivors. No unaudited claims.

### Killed

| Claim | Verdict | Killed by |
|---|---|---|
| R-00 (calibration corpse) | Killed(inconsistent) | The cited paper asserts the negation of the conclusion in its own abstract: "without contradicting the no-cloning theorem". The cloning construction additionally requires unit-fidelity teleportation, which the same authors published as a no-go one year earlier (arXiv:2101.10089, PRA 102, 052401). |
| R-01 addressability | Killed(inconsistent) | False of its own target. The violation's derivation applies a party-localising projector "as in [12, 85]", where [12] is the sLOCC paper, so party-assignability is INSTALLED to compute the violation, not removed to buy it. Independently: the claim's thesis is textbook framing in Morris et al., PRX 10, 041012, with ten citations, predating the violation paper. |
| R-02 superselection | Killed(vacuous) | The mechanism is absent from the target. The violation is computed AFTER projecting onto exactly one particle per location, so local particle number is definite and a U(1) particle-number superselection rule has no coherence to forbid. Wiseman-Vaccaro's accessible entanglement reduces to mode entanglement by an identity on such states, making the card's own observable a null operation. |

### Survived

(none)

### Unaudited

(none). R-02 was pre-committed to "Unaudited" if no adversary could settle
it. The adversary declined that exit and was right to: no entanglement
measure needed computing, because the measure reduces by an identity on
states of definite local particle number and the paper states its state has
one particle per region.

### Autopsy: what each corpse taught, and where it relocates

- **R-00** - A monogamy violation does not imply a no-cloning violation.
  The equivalence is proved only for MAXIMAL violation, only for
  distinguishable particles, and runs on unit-fidelity teleportation, which
  is forbidden in the indistinguishable regime on pain of signalling.
  *Relocates to:* nowhere. The territory is closed.
- **R-01** - The claim was not well posed: "cannot yield ANY cryptographic
  asymmetry" quantifies over all primitives with no security model and no
  adversary class, so it was unfalsifiable by exhibition-of-absence and no
  "Survived" verdict on it was earnable in principle. This should have been
  caught at the claim-card stage, before an adversary was spent. It also
  restated a question the source paper poses as OPEN as though it were an
  answer. *Relocates to:* the real, published, stronger limitation of the
  regime - no unit-fidelity teleportation with indistinguishable particles
  (arXiv:2101.10089). If a crypto floor exists here, that theorem is it,
  and it is not ours.
- **R-02** - Attacking a mechanism without first checking it is present in
  the target. Encoding in spin and path at fixed local particle number is
  the STANDARD way the field designs particle-number superselection out,
  and this paper is on the already-dodged side of that line by
  construction. *Relocates to:* local SU(2) superselection, which Bartlett,
  Rudolph & Spekkens identify as the restriction that actually bites on
  spin-encoded entanglement when parties lack a shared Cartesian frame.
  That is weaker, explicitly conditional, and NOTHING in this round audits
  it. It is a question, not a claim.

### Process defects recorded this round

1. Round 3 re-entered territory its own round-2 autopsy had already closed
   as published prior art. The generation step did not read the autopsy.
2. R-01 was accepted onto the slate without passing /falsify section 0:
   it had no stated adversary class and was unfalsifiable as written.
3. A claim card conflated two distinct frameworks by disjoint author
   groups (Morris et al. vs Lo Franco & Compagno), weakening its own
   sealed self-attack.
4. The R-00 adversary's verdict was filed to the wrong path's ledger
   because the brief named the source path and never stated where to file.

### Generation discipline for any round 4

- Read Das's thesis, arXiv:2503.08623, FIRST. It consolidates this entire
  construction and would have pre-empted both R-00 and R-01.
- Refuse at generation any card treating the monogamy violation as a
  co-existing tripartite resource: its two unit concurrences hold under
  mutually exclusive measurement settings.
- Refuse at generation any impossibility claim that quantifies over all
  primitives without naming a security model and an adversary class.
