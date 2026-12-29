# Handoff contract

Harnesses share files, not private memory. The active profile in `harness.config.json` decides which domain briefs a builder must load. `installMode` decides whether those harness files stay local or are committed.

## Required artifacts

| Stage | Producer | Artifact |
| --- | --- | --- |
| Project setup | Human or hub | `harness.config.json` |
| Standards refresh | Hub researcher | `docs/references/*.md` |
| Research | Hub researcher | `docs/specs/<feature>-research.md` |
| Architecture | Hub architect | `docs/ARCHITECTURE.md`, `docs/THREAT_MODEL.md` |
| Idea exploration | Hub orchestrator | Questions and options in the hub session; no spec file yet |
| Feature spec | Hub orchestrator | `docs/specs/<feature>.md` for `new`, `improve`, or `refactor`, after questions are answered |
| Implementation | Builder worktree | Commits on `feat/<role>` |
| Accessibility | A11y gate | `docs/compliance/a11y-report.json` |
| Security | Security gate | `docs/compliance/SECURITY_REVIEW.md`, `docs/compliance/security-report.json` |

Use the templates in `docs/templates/`. Keep standards detail in `docs/references/` rather than pasting full official manuals into each spec.

In `local` install mode, specs, briefs, and gate reports stay on the machine. Only application commits leave the repo.

## Spec minimum

A builder spec must name:

- Kind: `new`, `improve`, or `refactor`
- Feature id and goal
- Target paths
- Interfaces the builder may change
- Profile and enabled domain skills
- Acceptance checks
- Out-of-scope items

## Builder prompt shape

```text
Read harness.config.json and docs/specs/<feature>.md.
Load docs/references briefs required by the active profile.
Touch only <target paths>.
Do not edit policy, Docker gates, or other worktrees.
When done, summarize changed files and remaining risks.
```

## Gate failure loop

1. Gate writes a report and exits non-zero.
2. Hub reads the report, not the raw scanner logs.
3. Hub sends the failing findings plus the spec path back to the owning builder.
4. Re-run gates after the fix.

## Reference freshness

If `docs/references/SOURCES.md` is older than the current official release notes, the hub refreshes the briefs before builders start.
