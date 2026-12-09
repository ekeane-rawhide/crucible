# Crucible

A hypothesis engine that expects most hypotheses to die. You pick a
domain, Claude proposes candidate ideas, and an adversarial loop tries to
kill each one. Only what survives is reported, and what dies is recorded
with the reason.

It runs entirely as Claude Code skills. There is no code to install.

| Skill | Role |
|---|---|
| `/crucible <path-name>` | Start or continue an exploration path and drive the full loop |
| `/conjecture` | Generate: diverse candidate hypotheses as kill-ready specs, screened for prior art |
| `/falsify` | Kill: pre-register, vacuity checks, strongest baselines, disinterested adversary, honest verdicts |

## Quickstart

```bash
gh repo fork ekeane-rawhide/crucible --clone && cd crucible
claude
```

Then, inside Claude Code:

```text
/crucible stock-trading
```

That scaffolds `paths/stock-trading/`, asks you for a one-paragraph brief,
generates a slate of hypotheses, and runs each through `/falsify`. A worked
seed lives in `paths/stock-trading/`.

Other commands you can run directly:

```text
/conjecture   propose new hypotheses for the current path
/falsify      attack a specific claim or result you already have
```

## What you get

Everything for a path lives in `paths/<name>/`:

- `BRIEF.md`: domain, incumbent, what counts as a win
- `LEDGER.md`: append-only log of specs, sealed predictions, results, verdicts
- `slate/`: one claim card per hypothesis
- `RESULTS.md`: the honest scoreboard (survived, known, unaudited, killed)

## Why it is built this way

Instinct is trained on the world, so "wild new ideas" usually land one
rename away from existing work. In the project this came from, 3 of 3
instinct-born hypotheses were prior art, and 8 of 8 reported findings in
an earlier session were later destroyed, always caught by a reviewer with
no stake in the outcome. So Crucible makes the kill the product. See
`docs/LESSONS.md`.

## Ground rules

- A simulation cannot falsify the theory it implements. Prefer data the
  model did not generate.
- Generated ideas are never findings. Only a `/falsify` verdict counts.
- Nothing is labeled "survived" without a named adversarial attack.
- Nothing here is financial, medical or engineering advice. A surviving
  hypothesis is a candidate for further testing, not a recommendation.
