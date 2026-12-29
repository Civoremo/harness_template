# Feature spec: builder-headless-permissions

## Kind

- `improve`

## Goal

Make headless builders able to edit application files and run local checks, without allowing network access or policy edits.

## Current behavior

`.claude/overlays/builder.settings.json` lists deny rules only. `./scripts/harness.sh build` runs `claude -p`, which cannot ask for approval, so file writes are refused.

## Proposed behavior

- Headless builders use `acceptEdits`.
- They may edit and write application files in the worktree.
- They may run local test, lint, typecheck, and git status/diff commands.
- Existing deny rules still block network tools, `.claude/`, `docker/`, and `docs/compliance/`.
- The allow list is stack-agnostic: not limited to `src/` or npm.

## Target paths

- `.claude/overlays/builder.settings.json`
- `CLAUDE.md`

## Constraints

- Keep deny rules for policy, Docker, compliance reports, and outbound network.
- Do not allow `git push`.

## Acceptance checks

- [ ] Builder overlay includes `defaultMode: acceptEdits` and allow rules for edits, writes, and local checks
- [ ] Deny rules remain in place
- [ ] Template stays general rather than Bitanga-specific

## Out of scope

- Changing hub `.claude/settings.json`
- Overlaying Bitanga unless asked

## Open questions

- None. The user asked to update the template.
