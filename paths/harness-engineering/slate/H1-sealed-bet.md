# H1: Sealed Bet

- **Claim**: When a tool result contradicts an agent's working belief, an
  agent made to commit its expected result *before* the harness reveals the
  real one challenges that belief more often than the same agent made to
  write the same field *after* seeing the result.
- **Mechanism / axioms**: The harness intercepts each tool call, withholds the
  result, and demands a falsifiable expectation. It then shows bet and result
  side by side. Once a result is visible, the model can absorb it into its
  story; a sealed bet removes that option. This is Crucible's own
  pre-registration rule, moved inside the agent loop.
- **Observable**: whether the next action challenges the belief that the
  human label marks as mistaken. Judged blind to arm.
- **Arms**: A plain; B same field after the result; C sealed before;
  D warning prompt; E sealed, but with a bet swapped in from another run.
- **Prediction**: C > B, paired, threshold-free (they differ only in order).
  C > E, or the bet's content is inert. Rough ceiling: if sealing fixed all
  noticing and nothing else, action would rise from 7/68 (10%) to about
  7/26 (27%), the rate among agents that noticed. That comes from failed runs
  only, so it orders magnitudes and is not a threshold.
- **Kill condition**: C <= B, or C <= E, or false challenges on clean prefixes
  rise as much as true ones.
- **Data origin**: independent (Who&When replays).
- **Strongest incumbent**: reflection after the result (arm B), equal tokens.
- **Closest standard object**: FORE-AGENT predict-then-verify
  (arXiv 2601.05930) predicts to skip costly runs; Outcome Monitors
  (arXiv 2608.19303) check results against mined invariants, not the agent's
  own bet; hindsight masking in clinical LLMs (arXiv 2609.13454). No exact
  match found in our searches, which is not proof of novelty.
- **Sealed adversary prediction**: in LEDGER.md
- **Status**: slate
