---
description: Review the current branch and uncommitted changes
argument-hint: "[base-branch]"
allowed-tools: Bash(git status:*), Bash(git diff:*), Bash(git log:*), Read, Grep, Glob
---

Review the changes in this repository. Base branch: $ARGUMENTS (if empty, use the
default branch of `origin`).

Current status:

!`git status --short --branch`

1. Read the committed changes with `git diff <base>...HEAD`, then the uncommitted
   ones with `git diff HEAD`. Read untracked files too.
2. Read enough surrounding code to confirm each problem.
3. Look for bugs, security problems, missing tests and broken project rules.

Report findings by severity. Give the `file:line`, the failure scenario and a
suggested fix for each. Do not edit files. If nothing is wrong, say so.
