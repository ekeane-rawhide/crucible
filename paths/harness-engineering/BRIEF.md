# Brief: harness-engineering

Status: DRAFT. Defaults chosen by Claude; the user has not confirmed them.

- **Domain**: the software around an AI model (the harness): what it shows
  the model, when, and what it refuses to let pass.
- **Target gap**: agents that have contradicting evidence in front of them
  and do not act on it. In a hand-annotated study of 95 failed multi-agent
  runs, 68 contained contradicting evidence before the symptom. In 41 it was
  never mentioned, in 19 it was acknowledged and the agent continued
  unchanged, and in 7 it was acted on (arXiv 2611.13254, sec. 4.2; the three
  counts sum to 67, not 68). Current harnesses mostly manage context, tools,
  permissions and retries.
- **Incumbents to beat**: (a) a prompt warning to watch for contradictions;
  (b) reflection after each result; (c) an open-ended critic
  (arXiv 2606.26529); (d) locate the failure and ask for a re-check
  (arXiv 2608.02464).
- **Data available**: Who&When (github.com/ag2ai/Agents_Failure_Attribution,
  MIT): 184 failed runs of real agent systems, each with a human-labelled
  mistake step, mistake reason and ground truth. Independent of our
  hypotheses.
- **What a win means**: on paired replays, the mechanism beats the strongest
  incumbent at equal token spend, and does not raise false challenges on
  clean prefixes by as much as it raises true ones.
- **Constraints**: model calls run through the `claude` CLI on the user's
  plan. Pilot on a small model, then replicate on a second one.
- **Feasibility check**: data downloaded and parsed; CLI model calls work.
  Known limits:
  - Every run in the corpus failed, so it cannot give a base rate of success.
    Clean controls must be prefixes cut before the labelled mistake.
  - Live web state is gone, so runs can be replayed for a few turns, not
    completed. A second, live environment is needed before any claim about
    end-to-end task success.
  - GAIA questions may be in model training data. Check answer leakage with a
    question-only control.
