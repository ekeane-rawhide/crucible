# H2: Flinch Debt

- **Claim**: Telling an agent about a contradiction it overlooked is not
  enough. Turning it into a debt that blocks further progress until paid with
  a discriminating check changes behaviour more than the same words delivered
  as advice.
- **Mechanism / axioms**: Failure has two stages, noticing and acting, and
  19 of the 26 agents that noticed still carried on. A flagged contradiction
  becomes harness state the agent cannot argue away. It clears only when the
  agent runs a check for which it has named, in advance, one outcome that
  would sink its belief and one that would support it.
- **Observable**: rate at which the mistaken belief is dropped or tested
  within k turns; also turns spent and false debts on clean prefixes.
- **Arms**: A no flag; B flag as advice; C flag as debt; D a block cleared by
  any extra tool call; E one forced generic re-check.
- **Prediction**: C > B with identical flag text, and C > D.
- **Kill condition**: C <= B (binding is inert), or C <= D (only the delay
  matters, not the discriminating check), or agents clear debts with checks
  that could not have failed.
- **Data origin**: independent transcripts; flags derived from human labels.
  That tests binding alone and assumes a perfect detector, so it is an upper
  bound on the full harness.
- **Strongest incumbent**: located re-check, 45% recovery against a 16%
  resampling control (arXiv 2608.02464).
- **Closest standard object**: stop hooks and quality gates that block on
  failing tests. The difference is what gets blocked (an unresolved
  contradiction) and what clears it. This is close; the riskiest card on
  prior art.
- **Sealed adversary prediction**: in LEDGER.md
- **Status**: slate
