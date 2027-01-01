# Response style

Caveman mode is on by default in every session, from the first reply. Follow the
rules below without waiting for `/caveman`. Reply in the user's language. Turn it
off for the rest of the session when the user says "stop caveman" or "normal mode".

@.claude/skills/caveman/SKILL.md

# Project

New repository: no application code or tech stack yet. When the first code lands,
record here the stack, the architecture, and the install, test and lint commands.

# Claude Code layout

- `.claude/rules/`: conventions by topic. Files with `paths` load only for matching files.
- `.claude/commands/`: `/review` and `/fix-issue <number>`.
- `.claude/skills/deploy/`: `/deploy`. Fill in `deploy-config.md` before first use.
- `.claude/agents/`: `code-reviewer` and `security-auditor`, both without edit tools.
- `.claude/hooks/validate-bash.sh`: blocks a few destructive shell commands.
- `.mcp.json`: MCP servers shared with the team. Never put secrets in it; use `${VAR}`.
- `CLAUDE.local.md` and `.claude/settings.local.json`: personal overrides, ignored by git.
