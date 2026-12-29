# Claude Code

Read `AGENTS.md` and `harness.config.json` first. This project uses Claude Code as one harness among several. If `installMode` is `local`, do not commit or push harness files.

## Session types

- Interactive hub: start `claude` in the repo root with the committed `.claude/settings.json`.
- Headless builder: `./scripts/harness.sh build <role> "<task>"` which applies `.claude/overlays/builder.settings.json`.
- Gate review: prefer `./scripts/harness.sh gates`. Do not run Claude as a writer against application source during a gate.

## Subagents

Project subagents live in `.claude/agents/`. Use `builder` for a general worktree. Use `builder-ui`, `builder-api`, or `builder-auth` only when that slice exists.

## Skills and references

Skills load from `.claude/skills/` (symlink to `.agents/skills/`). Domain facts live in `docs/references/` and should be refreshed by the hub researcher when stale.

## Hooks

`.claude/hooks/protect-policy.sh` blocks writes to policy and gate configuration. Builder sessions also deny outbound network tools.
