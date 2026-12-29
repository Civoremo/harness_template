# Federal local-dev guardrails

Use this document when `harness.config.json` is set to the `federal` profile. The current source brief is `docs/references/federal-constraints.md`.

These notes do not make this template authorized for a given agency boundary.

## Data boundary

If the work involves CUI or non-public agency source, use a model endpoint that the organization has authorized for that data. Confirm current authorization status with the ISSO.

## Network

- Hub research may fetch allowlisted public standards hosts such as `designsystem.digital.gov`, `section508.gov`, `access-board.gov`, and `nist.gov`.
- Builder worktrees should use local dependencies only.
- Gate containers scan local files and should not need application write access.

## Least privilege

- Hub: read repo, write docs and reference briefs.
- Builder: write application paths in its worktree.
- A11y gate: write compliance reports.
- Security gate: read source, write compliance reports.

## Accessibility and security evidence

Follow `docs/references/section-508.md` and `docs/references/federal-constraints.md`. Automated scans stage evidence. Human review still owns conformance and ATO decisions.
