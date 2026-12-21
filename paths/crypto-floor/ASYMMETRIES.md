# The asymmetry map

Generation frame for round 2. Not findings. A screening tool and a
literature map, assembled 2026-12-21 from search snippets and abstracts;
few primary texts read in full.

## The screening criterion

Every working cryptosystem rests on an **asymmetry between the defender
and the attacker**. Not on an alphabet, not on a representation, not on
cleverness. If a candidate cannot name its asymmetry in one sentence, it
is not a candidate and should be discarded before any spec is written.

This is why bits -> qubits worked. The qubit did not help because it holds
"more" than a bit. It helped because no-cloning and measurement
disturbance are a **new asymmetry**: the eavesdropper cannot copy the
carrier without being detected. A representation change with no new
asymmetry buys nothing.

## The known asymmetries, and what each costs

| # | Asymmetry | Buys | Costs / status |
|---|---|---|---|
| 1 | Computation (hardness assumptions) | all of deployed public-key | unproven; the thing AI and quantum attack |
| 2 | Key material held in advance | perfect secrecy (OTP) | Shannon bound: H(K) >= H(M) |
| 3 | Adversary storage bound | everlasting security (BSM) | unenforceable; needs a pre-shared key anyway (C-00) |
| 4 | Channel noise | wiretap secrecy capacity | needs a physical advantage over the eavesdropper |
| 5 | Measurement disturbance / no-cloning / **monogamy of entanglement** | QKD, DIQKD, information-theoretic key *agreement*, uncloneable encryption | rate and distance bounded; needs an authenticated classical channel |
| 6 | Bounded quantum memory | commitments, OT | adversary memory grows with technology |
| 7 | Sequential time | time-lock, VDFs | gives no confidentiality against a patient adversary |
| 8 | Distributed trust | secret sharing, MPC, threshold | a corruption bound, not an absence of assumptions |
| 9 | Physical unclonability (PUFs) | device identity | noisy, needs fuzzy extractors, clonable in practice |
| 10 | Relativistic / no-signalling | bit commitment that is impossible otherwise | needs trusted distant agents; position verification is provably impossible |
| 11 | Undetectability (steganography) | "no message exists" | against Kerckhoffs; breaks on discovery |
| 12 | ??? | a new standard would live here | unclaimed |

**CORRECTION (2026-12-21, after round 2).** Row 5 above has been RENAMED
to include monogamy of entanglement. The original table treated monogamy as
a possible twelfth row; that was wrong. Poremba, Ragavan & Vaikuntanathan
(arXiv:2411.04730) recast cloning games as a restricted monogamy game and
show approximate no-cloning "emerges as a special case", so the relation is
{no-cloning} subset of {monogamy} - a containment along one axis, not two
axes. A row that strictly contains an existing row is a refinement of it.
Two further defects in this table, found by the same adversary and left
standing as a caution against trusting it: rows 3 and 6 are themselves
nested, because bounded quantum storage is the noise-free special case of
noisy storage; and no single paper enumerates asymmetries in this form, but
its quantum quadrant is covered by Sattath (arXiv:2210.14265) and
Broadbent-Schaffner (Des. Codes Cryptogr. 2016). The table is a working
aid, not a result.

**Round 2's actual question is row 12.** Not "design a cipher". Nothing in
rows 1-11 is unexplored, and the Crucible has already killed candidates
drawn from rows 1, 2, 3 and 8 in a single round.

## Why "key material smaller than the secret" has poor odds

It is not a hunch. It is Shannon (1949): for perfect secrecy the key must
carry at least as much entropy as the message, H(K) >= H(M). There is no
cleverness below that line, because the bound is a counting argument, not
a statement about any particular cipher.

So the question "can the pad corpus be smaller than the secret it
protects?" has exactly one honest form: **which non-standard resource do
you pay with instead of key length?** Every known answer is a row in the
table above, and each one is a named model from 1949-2023. The question is
closed as asked and open only in the form of row 12.

The deeper constraint on the computational route: one-way functions
existing implies P != NP, and the converse is not known. Cryptography
needs *average-case* hardness, which is strictly stronger than a
worst-case separation, and the worst-case-to-average-case relation for NP
is itself open. So "proven unbreakable public-key" is strictly harder than
the biggest open problem in computer science. Hirahara and coauthors have
characterized one-way function existence in terms of time-bounded
Kolmogorov complexity statements, but the relevant problem is not known to
be NP-complete, so it falls short of basing cryptography on NP-hardness.

## Ancient methods: what is actually salvageable

Honest summary: every pre-modern cipher is broken, and they all broke for
the same reason - they preserve structure that the plaintext's statistics
leak through. Substitution, transposition, polyalphabetic (Alberti,
Vigenere), the Jefferson wheel, Playfair, ADFGVX: all dead, all
instructive only as a lesson about structure.

Two things survive the screen:

1. **The one-time pad is older than its usual attribution.** Frank Miller,
   a Sacramento banker, published "Telegraphic Code to Insure Privacy and
   Secrecy in the Transmission of Telegrams" in 1882, about 35 years
   before Vernam (patent 1919) and Mauborgne. Identified by Steven
   Bellovin, who traced him through 1880 census records. Relevance: the
   only unconditionally secure cipher humanity has was invented by an
   amateur outside the field, which is the one historical data point in
   favour of the user's instinct. Note what it is not: Miller did not
   solve key distribution either.
2. **Steganography is a genuinely different axis** (row 11). Herodotus'
   tattooed messenger, Aeneas Tacticus. "No one knows a message exists" is
   not the same property as "no one can read it", and it composes with
   encryption rather than competing with it. It fails Kerckhoffs as a sole
   defence, but as a *layer* it is underexploited relative to its
   attention.

Not salvageable: unbroken-by-ignorance is not unbroken-by-design. The
Voynich manuscript and undeciphered scripts are evidence about lost
context, not about cryptographic strength.

## Quantum: where the real frontier is

Beyond QKD, which only does key agreement and is rate-limited, the live
area is primitives that have **no classical analogue at all**:

- **Certified deletion** (Broadbent-Islam 2020): return a quantum
  ciphertext and produce a *classical certificate* that it was deleted.
  Classically impossible - a classical bit can always be copied first.
  Now extended to publicly verifiable deletion, attribute-based
  encryption with everlasting security, and FHE from LWE.
- **The uncloneable bit** (preprint, March 2026): claims an
  *unconditional* proof of strong uncloneable security, based on Clifford
  2-designs, aimed at copy protection and certified deletion without
  computational assumptions. UNVERIFIED preprint; treat as a lead, not a
  result. If it holds it is the most relevant single item on this list.
- **Certified deniability** (CRYPTO 2026): deletion that leaves nothing
  behind beyond the knowledge that the object once existed.
- **Relativistic cryptography** (Kent 1999): uses the finite speed of
  light to get bit commitment that Mayers/Lo-Chau proved impossible from
  quantum mechanics alone. Real and unconditional, but needs trusted
  agents at distant stations, and secure position verification is
  provably impossible in both classical and quantum settings. One paper
  notes the no-signalling justification itself "postulates unknown physics".

## Beyond bits and qubits: the next step, and why it disappoints

The bit -> qubit move was not a change of notation. It was a change of
**state space**: from a classical probability simplex to a complex
Hilbert space. So "what comes after the qubit" is really "what other
state spaces could nature allow", and that question has a formal home:
**generalized probabilistic theories** (GPTs), which include superquantum
no-signalling boxes.

What is known, and it cuts against the hope:

- Quantum theory is **derivable** from information-theoretic axioms
  (Hardy; Chiribella-D'Ariano-Perinotti; Masanes-Muller), so there is
  little room to move without giving up something you wanted.
- **Bit commitment is impossible in GPTs too**: Sikora & Selby, Phys. Rev.
  A 97:042302 (2018), via cone programming, with a quantitative trade-off
  between the parties' cheating probabilities. Coin flipping likewise
  (Selby). Going beyond the qubit does not hand you the primitives
  quantum mechanics denies you.
- Stronger-than-quantum nonlocality makes communication complexity
  trivial (van Dam), which is itself an argument that such theories do not
  describe nature.

**The one genuine opening, and I had this backwards at first.** Barnum,
Dahlsten, Leifer & Toner, "Nonclassicality without entanglement enables
bit commitment": in GPTs that are locally non-classical but have *no
entangled states*, bit commitment IS possible, exponentially secure in
the number of systems. So the obstruction is entanglement, not
non-classicality. That is a real corner of theory-space where an
impossible primitive becomes possible. The catch is total: no such theory
is known to describe our universe, and you cannot deploy a cryptosystem in
a physics we do not have.

Other reframings of "what information is", judged honestly:

- **Continuous variables, qudits, topological/anyonic encodings**: real
  and useful, but they are different *encodings* within quantum theory,
  not new asymmetries. Topological encoding stores information in nonlocal
  degrees of freedom, which helps fault tolerance, not secrecy.
- **Algorithmic information** (Kolmogorov): information as shortest
  description rather than as entropy. This is a genuinely different axis
  and it touches cryptography's foundations directly - see the Hirahara
  characterization above. The most promising non-quantum reframing on
  this list.
- **Holographic / QEC-as-emergent-geometry** (Almheiri-Dong-Harlow):
  beautiful, genuinely a new way of seeing information, no crypto
  primitive attached.
- **Thermodynamic** (Landauer): bits cost energy. Already fully exploited
  as the 256-bit key argument; nothing left.

## What this means for "a new encryption standard"

Stated plainly, because the brief has not yet absorbed it:

1. **The cipher problem is already solved for the stated threat.**
   AES-256 and ChaCha20 have no known attack, AI or otherwise. Quantum
   gives Grover, a square-root speedup, leaving AES-256 at ~128-bit
   security. That is fine. There is no known quantum attack on symmetric
   cryptography beyond Grover.
2. Therefore "immune to AI and quantum" is **not a cipher requirement, it
   is a key-establishment requirement**. Every route in this document that
   died, died at key setup or verifiability - never in the cipher. That
   pattern has now repeated four times on this path.
3. **"Immune to AI" is not a well-defined property.** AI is a search
   process over attacks and proofs. Immunity to an unbounded search is
   unconditional security, which returns to row 2 and the Shannon bound.
   The requirement has to be restated as a named asymmetry or it cannot
   be tested.
4. A standard is not a design. NIST's PQC process ran from 2016, and SIKE
   and Rainbow both died *during* it after years of public review. One
   session cannot produce a standard. It can produce a screened candidate
   with a named asymmetry, which is what this engine is for.
