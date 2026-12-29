# Feature spec: claude-command-dictionary

## Kind

- `improve`

## Goal

Give Claude Code a command dictionary for hub work, and require question-first exploration before any spec or implementation.

## Current behavior

The hub scaffolds a spec as soon as a slug is named. Claude Code has no project slash commands. Spec writing starts from a long pasted prompt.

## Proposed behavior

- Claude Code exposes slash commands for explore, spec, implement, gates, and status.
- `/explore` inspects the app, discusses options, and asks clarifying questions. It writes no spec and changes no application code.
- Spec commands ask remaining questions first. They write `docs/specs/<slug>.md` only after those questions are answered or the user says to proceed with stated assumptions.
- Implement commands refuse to start until an approved spec exists.
- A readable dictionary lives at `docs/claude-commands.md`.

## Profile

- `general`
- Enabled skills: accessibility, authHardening

## User-facing outcome

A person can start Claude Code in the project, type `/explore <idea>`, answer questions, then use `/spec-new`, `/spec-improve`, or `/spec-refactor` before any builder work.

## Target paths

- `.claude/commands/`
- `docs/claude-commands.md`
- `CLAUDE.md`, `AGENTS.md`
- `.claude/agents/orchestrator.md`
- `.agents/skills/write-spec/SKILL.md`
- `.agents/skills/harness-handoff/SKILL.md`
- `docs/writing-specs.md`, `docs/handoffs.md`, `docs/specs/README.md`
- `README.md`, `docs/adopting.md`, `docs/local-only.md`
- `.cursor/rules/harness.mdc`

## Interfaces

- Claude Code slash commands under `.claude/commands/`
- Hub instructions in `CLAUDE.md` and `AGENTS.md`

## Constraints

- Do not edit `.claude/settings.json`, overlays, hooks, or Docker gate files.
- Keep the dictionary usable after a local overlay onto an existing app.
- Specs stay local when `installMode` is `local`.

## Acceptance checks

- [ ] `/explore`, `/spec-new`, `/spec-improve`, `/spec-refactor`, `/spec-complete`, `/spec-review`, `/implement`, `/gates`, and `/status` exist
- [ ] Hub instructions say to ask questions and explore ideas before writing a spec
- [ ] Spec commands do not write a spec while blocking questions remain
- [ ] Implement commands require an approved spec
- [ ] Overlay copies `.claude/commands/` with the rest of `.claude/`
- [ ] `./scripts/harness.sh gates` still passes

## Out of scope

- Changing application code in Bitanga or any overlayed app
- Adding new Claude Code permission rules in `.claude/settings.json`

## Open questions

- None. The request already names Claude Code commands and question-first spec writing.
