# Handoff reference brief

- Reviewed: 2026-12-29
- Contract: `docs/handoffs.md`
- Config: `harness.config.json`

## Why files beat shared memory

Each harness has its own context window, tools, and permissions. Markdown and JSON artifacts are the stable interface between Cursor, Claude Code, CI, and Docker gates.

## Required sequence

1. Read `harness.config.json` and load only the skills enabled by the active profile.
2. Hub writes `docs/specs/<feature>.md`.
3. Hub refreshes `docs/references/` if the source brief is stale or the profile needs a domain that was not reviewed.
4. Builders receive the spec path, target paths, and relevant reference brief paths.
5. Gates write `docs/compliance/` reports.
6. Failures return to the owning worktree as report summaries.

## Payload limits

Pass:

- spec path
- target directories from config or spec
- `git diff --stat` plus the files that changed
- gate report path and failing rule ids

Do not pass:

- full repository dumps
- secrets or `.env` files
- another agent's full transcript
- instructions for a reviewer to patch its own findings

## Role split

- Orchestrator plans and routes
- Researcher updates reference briefs from official sources
- Architect writes architecture and threat model
- Builders implement one slice
- A11y and security gates report only

## Profile switch

- `general`: accessibility and auth skills as needed; USWDS and federal constraints stay off unless the project opts in
- `federal`: USWDS, Section 508, auth hardening, and federal constraints all on

Set the profile before the first builder starts so later harnesses inherit the same rules.
