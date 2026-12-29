# Feature spec: status-claude-login

## Kind

- `improve`

## Goal

Make harness status and `/status` report Claude Code login method, plan, and billing path.

## Current behavior

`./scripts/harness.sh status` and `/status` show project root, profile, installMode, git state, and overlay hide. They omit Claude login and plan.

## Proposed behavior

Status also reports:

- whether Claude Code is installed and logged in
- login method and plan when the CLI provides them
- whether `ANTHROPIC_API_KEY` is set, because that switches billing to API usage
- sign-in expiry when available

Do not print tokens or API keys.

## Profile

- `general`

## User-facing outcome

Running status shows the Claude plan and login used for billing.

## Target paths

- `scripts/harness.sh`
- `scripts/claude_status.py`
- `.claude/commands/status.md`
- `docs/claude-commands.md`

## Interfaces

- `claude auth status`
- `./scripts/harness.sh status`
- `/status`

## Constraints

- Do not print secrets.
- Keep working if Claude Code is not installed.

## Acceptance checks

- [ ] Status includes Claude login and plan on this machine
- [ ] Status warns when `ANTHROPIC_API_KEY` is set
- [ ] `/status` instructions ask for the Claude section
- [ ] `./scripts/harness.sh gates` still passes

## Out of scope

- Changing Claude login
- Buying or upgrading a plan

## Open questions

- None. The missing status fields are named.
