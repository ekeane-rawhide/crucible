---
name: conjecture
description: The generate half of the Crucible engine. Produce candidate hypotheses (mechanisms, laws, control schemes, model extensions) as kill-ready specs, screened for prior art and testable on data the model did not generate, then hand each to /falsify. Use when asked to brainstorm, invent, propose or explore new hypotheses, find what to test next, or run the "wild hypothesis foundry". Never reports a hypothesis as a finding; its output is a ranked slate of falsifiable candidates.
---

# /conjecture: the generate half of Crucible

Empirical lesson from the Wild Hypothesis Foundry: hypotheses generated
from raw instinct, with real effort at strangeness, landed within one
rename of named mathematics 3 times out of 3 (0 for 4 by Round 2).
Instinct is trained on the world, and the world already did the work.
So generation here is not "think of something wild." It is
generate, screen for prior art, specify the kill, then test on data that
can say no.

Generation never counts as evidence. Only /falsify produces verdicts.

## Arguments (optional refinement)

`/conjecture <text>` treats the text as a steer, not a new topic. Accept
any of: a hunch to include ("I think X drives Y"), a family to emphasize
("focus on negations"), a constraint ("only ideas testable on public data"),
a claim to build on or avoid, or a prior corpse to relocate from. A
user-supplied hunch becomes a candidate and goes through the same prior-art
screen and kill as every other. With no text, use the current path's
`BRIEF.md` and `RESULTS.md` (including autopsy relocations) as the steer.

## 1. Frame the target

State the domain, the incumbent that currently solves it, and the gap you
would have to beat. A hypothesis with no named incumbent has not been
looked at hard enough.

## 2. Generate wide, with forced diversity

Produce 6 to 10 candidates in distinct families, for example:
- **Mechanism**: a new causal story for an observed regularity.
- **Transfer**: a verified law from one domain applied to another
  (the way the routing-exponent model moved to microgrids).
- **Extension**: relax a fixed parameter into a state variable.
- **Negation**: take a standard assumption and assert its failure region.
- **Boundary**: where a known law should stop holding (use the model's own
  phase boundaries and what each domain silently hardcodes).

Include at least one candidate you expect to be killable; use it as the
calibration corpse for /falsify's adversary gate.

## 3. Write each as a kill-ready spec (one screen)

- **Axioms / mechanism** in plain terms, with domain stated and every
  theorem claimed only on the domain actually discharged.
- **Observable**: what is measured, and how the measurement avoids being
  the model's own output.
- **Numeric prediction** with its derivation, not a guessed threshold.
- **Kill condition** written beside the prediction.
- **Sealed adversary prediction**: the prior art you expect to be named.

## 4. Prior-art screen before any simulation

For each candidate, state the closest standard object and whether the
mechanism's closed form is a known estimator or formalism. Reduce
the slate: discard or relabel as "known rediscovery" anything that is one
rename away. Search literature when tools allow; do not rely on memory
alone. Cost is minutes; the sim it saves is hours.

## 5. Prefer testable-on-independent-data

Rank survivors by whether a test exists whose data the model did not
generate (real series, public datasets, held-out mechanisms), and by
whether the mechanism toggle can move the verdict (vacuity-resistant).
Pure self-consistency simulations rank last and are labeled as such.
Check feasibility before committing: is the data accessible, long enough,
and large enough to separate the model from a trivial control?

## 6. Order and hand off

Rank by (value if true) x (probability it survives the screen) x
(cheapness of a decisive test). Hand the top candidates to /falsify with
their spec cards. Run the calibration corpse first. Cap the active slate
at three so each gets a real adversary.

## 7. Autopsy feeds the next round

When /falsify kills a candidate, extract the relocation: what the corpse
taught, which adjacent question it exposes, which prior art now defines
the real frontier. Seed the next generation round from these, not from
fresh instinct. Log the generation round, specs, sealed predictions and
verdicts in the ledger.

## Never

- Call a generated idea a discovery, law or finding.
- Skip the prior-art screen because the idea feels new.
- Test only on data produced by the hypothesis's own equations and
  report the result as validation.
- Pick a baseline the hypothesis can trivially beat.
