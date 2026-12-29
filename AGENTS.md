# Agent instructions

This repository is a multi-harness template for any new project. Follow the harness role and the active profile.

## Start here

1. Read `harness.config.json`.
2. Read `docs/handoffs.md`.
3. Load only the skills enabled by the profile:
   - Always available: `.agents/skills/harness-handoff/SKILL.md`
   - Accessibility: `.agents/skills/section-508/SKILL.md`
   - Auth files: `.agents/skills/auth-hardening/SKILL.md`
   - Federal profile: `.agents/skills/uswds/SKILL.md` and `.agents/skills/fed-security/SKILL.md`
4. Prefer the local briefs in `docs/references/` over memory of older standards.

## Roles

- **Hub / orchestrator**: plan, research, refresh reference briefs, write specs, route work.
- **Builder**: implement only the assigned spec slice inside the current worktree.
- **A11y gate**: run tests against a live page. Write reports under `docs/compliance/`.
- **Security gate**: scan and report. Do not patch findings in the same session.

## Shared contract

- Pass paths, diffs, profile, and report summaries. Do not dump the whole repo.
- If a gate fails, fix the responsible worktree, then re-run `./scripts/harness.sh gates`.
- Do not treat automated scans as full Section 508 or NIST conformance.

## Out of scope for agents

- Editing `.claude/settings.json`, `.claude/overlays/`, `.claude/hooks/`, or `docker/sec/`
- Fetching the open internet from a builder worktree
