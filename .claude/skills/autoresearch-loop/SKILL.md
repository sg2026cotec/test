---
name: autoresearch-loop
description: 'Improve something measurable by testing one change at a time, and keeping only the changes that raise the score. Use for "autoresearch", "optimise until the score goes up", "experiment loop", "boucle d''amélioration", "teste des variantes jusqu''à ce que ça s''améliore".'
---

# Autoresearch loop

The loop is only as good as its score. Agree on the setup before the first run.

## Setup

1. **Score**: one command that prints one number. State whether higher or lower is better.
2. **Scope**: the files that may change. The scoring code and its test data never do.
3. **Guards**: checks that must still pass, such as the test suite, cost or speed.
4. **Budget**: maximum runs, time and spending.
5. **Noise**: run the unchanged version three times. A gain smaller than the spread is not a gain.

Keep a second data set out of the loop for the final check. If there is none, say that the gain may not hold elsewhere.

## Loop

1. Write one hypothesis and make one change.
2. Run the score and the guards.
3. Keep the change if the score improves beyond the noise and the guards pass. Otherwise undo that change only.
4. Log the run: number, change, score, kept or not, lesson.

Work on a separate branch, with one commit per kept change. Never discard work that was there before the loop.

Stop at the budget, at the target, or after five runs in a row without a gain.

## Report

Give the starting score, the final score, the score on the kept-out data, the changes kept, and what failed. If a gain comes from gaming the score, undo it and say so.
