# Multi-harness agent template

A reusable hub-and-spoke harness for new projects. One orchestrator plans and routes work. Builders edit code in Git worktrees. Accessibility and security gates run in restricted environments and write reports back through the filesystem.

The template does not assume a language, framework, or federal profile. Copy it into a repo, set `harness.config.json`, and keep the local reference briefs current.

This is a starting point for local development. It is not a FedRAMP authorization, an ATO package, or a complete Section 508 conformance program.

## Adopt in a new project

1. Copy this template into the new repository, or use it as the repo root.
2. Edit `harness.config.json`:
   - `profile`: `general` or `federal`
   - `paths.source`: the directories this project actually uses
   - `a11y.targets`: built HTML files or leave discovery on
3. Put application code in `src/` or the paths you configured.
4. Commit once, then create worktrees as needed.

See [Adopting this template](docs/adopting.md).

## Profiles

| Profile | What turns on |
| --- | --- |
| `general` | Harness roles, accessibility checks, auth hardening when auth files change |
| `federal` | Everything in `general`, plus USWDS, Section 508, and federal engineering constraints |

Domain rules live in `docs/references/` and were reviewed on 2026-12-29 against the official sources listed there.

## Harness contexts

| Harness | Role | Isolation | Writes |
| --- | --- | --- | --- |
| Hub | Orchestration, research, architecture | Main checkout | Specs, reference briefs, routing |
| Builders | App, UI, API, auth, refactor | Git worktrees | Application code in that worktree |
| A11y / browser gate | Tests and WCAG checks | Docker or local fallback | `docs/compliance/a11y-report.json` only |
| Security gate | Secrets, risky patterns, lockfiles | Read-only scan | `docs/compliance/SECURITY_REVIEW.md` only |

## Quick start

```bash
# Plan in the hub and write docs/specs/<feature>.md

./scripts/harness.sh worktree add app
./scripts/harness.sh build app "Implement docs/specs/feature-01.md"
./scripts/harness.sh gates
```

If Docker is available, gates prefer the compose files in `docker/`. Otherwise they fall back to local scanners.

## Layout

```text
harness.config.json      Project profile, paths, and a11y targets
.agents/skills/          Canonical skills
.claude/                 Claude Code settings, agents, hooks, overlays
.cursor/rules/           Cursor rules
docs/references/         Dated briefs for USWDS, 508, auth, federal constraints, handoffs
docs/specs/              Feature specs
docs/compliance/         Gate reports
scripts/harness.sh       Worktree, builder, and gate loop
src/                     Default application root
fixtures/a11y/           Sample page used when no app build is present
```

## Docs

- [Adopting this template](docs/adopting.md)
- [Architecture](docs/architecture.md)
- [Handoff contract](docs/handoffs.md)
- [Reference sources](docs/references/SOURCES.md)
- [Federal local-dev notes](docs/federal-guardrails.md)
