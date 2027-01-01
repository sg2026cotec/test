---
name: code-review-checklist
description: Review code against the user's own team checklist and report pass, fail or not applicable for each item. Use for "apply my checklist", "check this against our review rules", "revue de code avec ma checklist". For general bug hunting, use the built-in code-review.
---

# Code review with a checklist

The checklist is in `references/checklist.md`. It starts with sensible defaults. The user should edit it to match their own rules.

1. Find the change: the named files or PR, otherwise the diff of the current branch.
2. Read the checklist, the diff, and enough surrounding code to understand it.
3. Judge each item. A failure needs a file, a line and a concrete case where it causes a problem. If you cannot give that case, report it as a question.
4. Run the project's tests and linter when available. Say which ones you ran.

Output:

- **Verdict**: ready, or changes needed
- **Failures**, most serious first: `file:line`, problem, consequence, suggested fix
- **Questions**
- **Checklist**: each item with pass, fail or not applicable

Do not report style points that the linter handles. Do not change code or post comments unless asked.
