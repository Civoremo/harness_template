# Multi-harness agent template

A reusable hub-and-spoke harness for new and existing projects. One orchestrator plans and routes work. Builders edit code in Git worktrees. Accessibility and security gates run in restricted environments and write reports back through the filesystem.

The template does not assume a language, framework, or federal profile. Overlay it onto a repo, set `harness.config.json`, and keep the local reference briefs current.

This is a starting point for local development. It is not a FedRAMP authorization, an ATO package, or a complete Section 508 conformance program.

## Adopt an existing project

Default: keep the harness local and off the remote.

```bash
git clone git@github.com:Civoremo/harness_template.git
./harness_template/scripts/overlay.sh /path/to/existing-repo --local
```

`--local` hides the overlay with `.git/info/exclude`. Contributors cloning the app repo will not see the harness. `git add .` stages application files only. Commit and push only those files.

Use `--shared` only if the team wants the harness committed.

See [Adopting this template](docs/adopting.md) and [Local-only overlay](docs/local-only.md).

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
# In Claude Code: /explore add the first feature
# Answer questions, then: /spec-new feature-01 Add the first feature
# After the spec is approved: /implement feature-01 app

./scripts/harness.sh worktree add app
./scripts/harness.sh build app "Implement docs/specs/feature-01.md"
./scripts/harness.sh gates
./scripts/harness.sh status
```

If Docker is available, gates prefer the compose files in `docker/`. Otherwise they fall back to local scanners.

## Layout

```text
harness.config.json      Project profile, install mode, paths, and a11y targets
.agents/skills/          Canonical skills
.claude/                 Claude Code settings, commands, agents, hooks, overlays
.cursor/rules/           Cursor rules
docs/references/         Dated briefs for USWDS, 508, auth, federal constraints, handoffs
docs/specs/              Feature specs
docs/compliance/         Gate reports
scripts/overlay.sh       Copy the harness into an existing repo
scripts/harness.sh       Worktree, builder, gate loop, local hide/status
src/                     Default application root
fixtures/a11y/           Sample page used when no app build is present
```

## Docs

- [Claude Code commands](docs/claude-commands.md)
- [Writing specs](docs/writing-specs.md)
- [Adopting this template](docs/adopting.md)
- [Local-only overlay](docs/local-only.md)
- [Architecture](docs/architecture.md)
- [Handoff contract](docs/handoffs.md)
- [Reference sources](docs/references/SOURCES.md)
- [Federal local-dev notes](docs/federal-guardrails.md)
