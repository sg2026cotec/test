---
name: commit-writer
description: Write a clean commit message from the staged changes. Use for "write a commit message", "commit this", "message de commit", "rédige le commit".
---

# Commit writer

1. Read `git diff --staged`. If nothing is staged, read `git diff` and say so.
2. Read `git log --oneline -10` and follow the style of the repository. Its habits win over the defaults below.
3. If the diff holds unrelated changes, suggest separate commits.

Default format:

```
Short summary in the imperative, up to 50 characters

Why the change was needed, and any effect that the diff does not
show. Wrap lines at 72 characters.
```

- Skip the body when the summary says everything.
- Explain why. The diff already shows what.
- State breaking changes clearly.
- Mention an issue number only if it is known.
- Warn the user if the diff contains a secret, and do not commit it.

**Example**
Input: a retry was added around the payment call after timeouts
Output: `Retry payment call on timeout`

Commit only if the user asked for a commit, not only for a message. Keep any attribution lines that the environment requires.
