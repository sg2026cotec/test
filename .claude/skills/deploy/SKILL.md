---
name: deploy
description: Deploy the project to a configured environment, with checks before and after.
argument-hint: "<environment>"
disable-model-invocation: true
---

# Deploy

Target environment: $ARGUMENTS

1. Read [deploy-config.md](deploy-config.md). If the environment is missing or any
   value it needs is `TODO`, stop and ask the user. Never guess a deploy command.
2. Check that the working tree is clean and the branch is the one configured.
3. Run the configured checks. Stop at the first failure.
4. Show the environment, commit and deploy command. For production, wait for
   explicit confirmation from the user.
5. Run the deploy command, then the health check.
6. If the health check fails, report it and propose the configured rollback.
   Do not roll back without confirmation.
7. Report the environment, the commit and the health check result.
