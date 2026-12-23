# H3: Amnesiac Twin

- **Claim**: Disagreement between an agent and a memoryless twin, given the
  same goal and current state but not the history, says when to drop the
  history better than any fixed schedule with the same number of resets.
- **Mechanism / axioms**: If the twin would do the same thing, history is
  harmless. If it would not, the action comes from the past, not the present.
  That is either earned knowledge or momentum, and the harness makes the agent
  cite the past observation that justifies the difference, or resets.
- **Observable**: whether twin disagreement is higher at or after the labelled
  mistake than before it, at matched depth in the run.
- **Prediction**: disagreement separates post-mistake from pre-mistake steps
  better than step number and context length do (AUC, paired by run).
- **Kill condition**: step number or context length does as well; or the
  resampling control (agent against itself, full history) disagrees equally.
- **Data origin**: independent (Who&When replays).
- **Strongest incumbent**: periodic clipping of history (arXiv 2602.03664).
- **Closest standard object**: the same paper compares long- and
  short-history actions. In the parts we read, that builds training pairs and
  its runtime clearing is on a schedule, not triggered by disagreement.
- **Sealed adversary prediction**: in LEDGER.md
- **Status**: slate
