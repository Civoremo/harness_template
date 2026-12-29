# Agent instructions

This repository is a multi-harness template for new and existing projects. Follow the harness role, the active profile, and `installMode`.

## Start here

1. Read `harness.config.json`.
2. Read `docs/handoffs.md` and `docs/claude-commands.md`.
3. Load only the skills enabled by the profile:
   - Always available: `.agents/skills/harness-handoff/SKILL.md` and `.agents/skills/write-spec/SKILL.md`
   - Accessibility: `.agents/skills/section-508/SKILL.md`
   - Auth files: `.agents/skills/auth-hardening/SKILL.md`
   - Federal profile: `.agents/skills/uswds/SKILL.md` and `.agents/skills/fed-security/SKILL.md`
4. Prefer the local briefs in `docs/references/` over memory of older standards.

## Roles

- **Hub / orchestrator**: explore ideas, ask clarifying questions, then write specs for new features, improvements, and refactors, then route work. Do not write a spec while blocking questions remain. Do not implement during spec writing.
- **Builder**: implement only the assigned spec slice inside the current worktree.
- **A11y gate**: run tests against a live page. Write reports under `docs/compliance/`.
- **Security gate**: scan and report. Do not patch findings in the same session.

## Shared contract

- Pass paths, diffs, profile, and report summaries. Do not dump the whole repo.
- If a gate fails, fix the responsible worktree, then re-run `./scripts/harness.sh gates`.
- Do not treat automated scans as full Section 508 or NIST conformance.
- If `installMode` is `local`, keep harness files untracked. `git add .` is allowed; it must not stage harness files. Commit only application files. Do not mention the harness in commit messages or pull requests.

## Out of scope for agents

- Editing `.claude/settings.json`, `.claude/overlays/`, `.claude/hooks/`, or `docker/sec/`
- Fetching the open internet from a builder worktree
- Committing or pushing the local harness overlay when `installMode` is `local`
