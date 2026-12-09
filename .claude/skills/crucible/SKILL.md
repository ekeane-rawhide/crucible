---
name: crucible
description: Start or continue an exploration path and drive the whole Crucible loop (brief, generate, screen, test, kill, report). Use when the user wants to explore a domain such as any model, strategy or question, says "run crucible on X", "explore X", "start a new path", or wants hypotheses generated and tested end to end. Orchestrates /conjecture and /falsify.
---

# /crucible: drive a path end to end

Argument: a path name, any short slug for the topic. If none is given, ask for one.

## 1. Scaffold or resume

If `paths/<name>/` exists, read `BRIEF.md`, `LEDGER.md` and `RESULTS.md`
and resume from the last ledger entry. Otherwise create it from
`templates/`: `BRIEF.md`, `LEDGER.md`, `RESULTS.md`, and an empty `slate/`.

## 2. Brief (ask the user, keep it short)

Fill `BRIEF.md` with: domain, the incumbent approach to beat, what data is
available and whether it is independent of any model, what a win means in
numbers, and constraints (time, cost, tools). Ask at most four questions;
propose defaults for the rest. Check data feasibility now: is it accessible,
long enough and large enough to separate a model from a trivial control?

## 3. Generate

Invoke `/conjecture` for the path. Result: a slate of at most three active
claim cards in `slate/`, each screened for prior art, plus one planted
killable calibration claim. Show the user the slate and let them veto or
add an instinct-born idea of their own; user ideas go through the same
screen and the same kill.

## 4. Test and kill

For each claim, invoke `/falsify`: claim card, sealed adversary prediction
in the ledger, the test on independent data, vacuity and analyst-choice
sweeps, a matched trivial control, then a disinterested adversary subagent.
Run the calibration claim first; halt if it survives.

## 5. Report

Update `RESULTS.md` with the four verdict classes. Lead with what died and
why. For each corpse write one line on what it taught and where it
relocates. Offer to run another round seeded by those relocations. Stop
after two failed repairs on any claim.

Keep each step's output short and keep the user informed of the next step.
