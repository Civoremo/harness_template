# Feature spec: project-audit-harness

## Kind

- `new`

## Goal

Add an audit harness that reviews an existing project from the repository and a running dev server, writes one audit report, and proposes follow-up specs without changing application code.

## Current behavior

An existing project can be overlaid locally. Security and accessibility gates can scan parts of it. There is no `/audit` command and no harness that reviews architecture, code quality, UX, accessibility of the real pages, auth, and security together.

## Proposed behavior

- A new audit harness inspects the repository and a configured running URL.
- Coverage includes:
  - security and secrets
  - accessibility of the real running pages
  - architecture and code structure
  - UX and visual issues from screenshots
  - auth and session handling
  - tests, lint, and dependency health
- It writes one local report and proposed follow-up spec outlines.
- It does not edit application code, create worktrees, or implement fixes.
- If the dev server is down, or no URL is configured, it still audits the repository and records that the live-site checks were skipped.
- After the user reviews the report, the hub can turn approved findings into specs with the existing spec commands.

## Profile

- `general` or `federal`
- Load accessibility always; auth hardening when auth files exist; USWDS, Section 508, and federal constraints only when the profile enables them

## User-facing outcome

You overlay an existing repo, start the app, run `/audit`, read one report with findings and proposed specs, then decide what to spec next.

## Target paths

- `harness.config.json`
- `scripts/harness.sh`
- `scripts/config.py`
- `scripts/audit/` 
- `.claude/agents/project-auditor.md`
- `.claude/commands/audit.md`
- `docs/claude-commands.md`
- `docs/handoffs.md`
- `docs/architecture.md`
- `AGENTS.md`, `CLAUDE.md`, `README.md`
- `docs/audit/` for local reports, screenshots, and proposed spec outlines
- Existing gates under `scripts/gates/` may be reused, not replaced

## Interfaces

- Config:

```json
"audit": {
  "enabled": true,
  "url": "http://localhost:3000",
  "pages": ["/"],
  "output": "docs/audit"
}
```

- Shell: `./scripts/harness.sh audit`
- Claude Code: `/audit`
- Artifacts:
  - `docs/audit/AUDIT_REPORT.md`
  - `docs/audit/audit-report.json`
  - `docs/audit/screenshots/` when the server is reachable
  - `docs/audit/proposed-specs.md`

## Constraints

- Report and propose only. Do not patch application code in the audit session.
- Do not treat automated scans as full Section 508, NIST, or ATO conformance.
- Do not use the a11y fixture page as proof that the real site is accessible.
- Reuse existing security and a11y gates where they help, and say when a live URL was or was not checked.
- Keep audit artifacts local when `installMode` is `local`.
- Do not edit `.claude/settings.json`, overlays, hooks, or Docker security gate files.
- Overlay copies the new audit files. This spec does not require overlaying or auditing Bitanga.

## Acceptance checks

- [ ] `harness.config.json` can name a running URL and pages for audit
- [ ] `./scripts/harness.sh audit` writes `docs/audit/AUDIT_REPORT.md`, `docs/audit/audit-report.json`, and `docs/audit/proposed-specs.md`
- [ ] The report covers security, accessibility, architecture, UX, auth, and tests/lint/dependencies
- [ ] Live-page accessibility and screenshots run when the URL is reachable
- [ ] A down or missing URL is recorded; the repo audit still completes
- [ ] `/audit` tells Claude Code to summarize findings, propose follow-up specs, and stop without implementing
- [ ] No application source is changed by the audit command
- [ ] `./scripts/harness.sh gates` still passes

## Out of scope

- Overlaying or auditing Bitanga in this change
- Implementing the visual design harness
- Auto-writing approved feature specs
- Fixing findings
- Committing audit artifacts to an app remote

## Open questions

- None. The user chose: audit harness, all coverage areas, repository plus running dev server, one report plus proposed follow-up specs, template only.
