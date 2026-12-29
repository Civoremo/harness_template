# Claude Code

Read `AGENTS.md`, `harness.config.json`, and `docs/claude-commands.md` first. This project uses Claude Code as one harness among several. If `installMode` is `local`, do not commit or push harness files.

## Command dictionary

Start in the project root with `claude`. Use the slash commands in `.claude/commands/`:

- `/explore <idea>` — inspect the app, discuss options, ask questions. Write nothing.
- `/spec-new`, `/spec-improve`, `/spec-refactor` — write a spec only after questions are answered
- `/spec-complete`, `/spec-review` — finish or check a spec
- `/implement <slug> [role]` — build only from an approved spec
- `/gates`, `/status`, `/commands`

Ask clarifying questions and explore ideas before any spec or work begins.

## Session types

- Interactive hub: start `claude` in the repo root with the committed `.claude/settings.json`. Explore and ask questions first. Write specs only after the idea is clear.
- Headless builder: `./scripts/harness.sh build <role> "<task>"` which applies `.claude/overlays/builder.settings.json`.
- Gate review: prefer `./scripts/harness.sh gates`. Do not run Claude as a writer against application source during a gate.

## Subagents

Project subagents live in `.claude/agents/`. Use `builder` for a general worktree. Use `builder-ui`, `builder-api`, or `builder-auth` only when that slice exists.

## Skills and references

Skills load from `.claude/skills/` (symlink to `.agents/skills/`). Domain facts live in `docs/references/` and should be refreshed by the hub researcher when stale.

## Hooks

`.claude/hooks/protect-policy.sh` blocks writes to policy and gate configuration. Builder sessions also deny outbound network tools.
