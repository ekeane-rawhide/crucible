# Ledger (append only, never edit earlier entries)

## 2026-12-23 Round 1: generation and prior-art screen

Eight instinct candidates. Five dropped or relabelled before any test:

| Candidate | Outcome | Closest object |
|---|---|---|
| Goal-blind observer that never sees the task | dropped, near-known | open-ended critic restored every omission in a 24-scenario probe (arXiv 2606.26529) |
| Remove the evidence, see if the action still happens | dropped, near-known | counterfactual dependence tests on tool traces (NeurIPS 2026, 172668) |
| Prove an undo works before allowing an action | dropped, near-known | GoEx (arXiv 2404.06921), POLAR (arXiv 2610.08082) |
| Sabotage the work, see if the agent's own check notices | dropped, near-known | mutation testing; agent tests kill 68.1% of mutants (arXiv 2611.34875). No runtime gate found, but it is one step away |
| Majority vote of agent copies | kept as planted corpse K0 | self-consistency |
| Sealed Bet | H1 | see card |
| Flinch Debt | H2 | see card |
| Amnesiac Twin | H3 | see card |

Read in full text or by text search of the PDF: 2611.13254, 2611.34875,
2606.26529, 2608.02464. 2602.03664: about 30% read directly. All other
citations rest on search summaries or abstracts and are not verified.

Relocation: "make the agent notice" is occupied territory. The open part
appears to be the step from noticing to acting (19 of 26 who noticed
continued unchanged).

Sealed adversary predictions (do not show to the adversary):
- H1: reduces to predictive coding / predict-then-verify; or "any extra
  structured field helps", so arm B ties arm C.
- H2: reduces to stop hooks or design-by-contract; or rigged, because flags
  come from human labels no real harness would have.
- H3: disagreement is just sampling noise or a proxy for step number; or the
  twin lacks needed facts, so it disagrees most when history is useful.
- K0: self-consistency, by name.

These are not test pre-registrations. Sample sizes, judge protocol and
analysis choices get their own entry before any run.
