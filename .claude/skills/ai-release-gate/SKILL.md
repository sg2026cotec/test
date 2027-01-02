---
name: ai-release-gate
description: 'Decide whether an AI feature is good enough to ship by comparing it with what people use today. Use for "is this AI ready to ship", "AI metrics", "evaluate this AI feature", "compare AI with the current process", "est-ce que l''IA est assez bonne", "évaluer une fonction IA".'
---

# AI release gate

Ship only when the AI beats what people use today, on real cases.

1. **Baseline**: name the current method, such as a person, a rule, a search or nothing. Measure it on the same cases.
2. **Cases**: real examples with their expected result, including rare, unclear and hostile inputs. Remove personal data. Fewer than 30 cases gives a first impression, not a decision.
3. **Measures**: one main quality measure, plus serious errors, time and cost per task.
4. **Threshold**: set the pass mark and the serious-error limit before looking at the results.
5. **Run**: same cases for both. Hide which output is the AI's when people judge. If a model judges, check a sample of its marks by hand.
6. **Decide**: ship, ship to a small group, keep a human check, or do not ship.

Return a table with measure, baseline, AI, difference and number of cases, then the decision, the worst failures and what would change the decision.

Rules:

- An average can hide a serious error. Show serious errors apart.
- Never invent a baseline. If it was not measured, measuring it is the next step.
- After release, name what to watch, the level that triggers a rollback, and who does it.
