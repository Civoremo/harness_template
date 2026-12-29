# Feature spec: visual-design-harness

## Kind

- `new`

## Goal

Add a fifth harness that captures the running app before a spec is written, shows the screenshots, and proposes design changes in writing.

## Current behavior

The harness has four roles: hub, builders, a11y gate, and security gate. Design discussion is text only. No harness step opens a running dev server, saves screenshots, or proposes visual changes from those images.

## Proposed behavior

- A design harness runs before spec writing, during idea exploration.
- It reads a configured running URL, such as `http://localhost:3000`.
- It captures screenshots of configured pages and saves them locally.
- It writes a short design note with proposed changes based on those screenshots and the user's idea.
- It does not write a feature spec, create a worktree, or edit application code.
- If the dev server is not running, or no URL is configured, it stops and says what to start or configure.
- After the user reviews the screenshots and proposed changes, the hub can continue with `/explore` questions and then a spec.

## Profile

- `general` or `federal`
- Enabled skills: accessibility; USWDS and Section 508 only when the profile enables them

## User-facing outcome

You can start the app, run `/design <idea>`, look at the saved screenshots, read the proposed changes, then decide what belongs in the spec.

## Target paths

- `harness.config.json`
- `scripts/harness.sh`
- `scripts/config.py`
- `scripts/design/` or `scripts/gates/design.sh`
- `docker/` only if a screenshot runner needs it
- `.claude/agents/design-reviewer.md`
- `.claude/commands/design.md`
- `.claude/commands/explore.md`
- `docs/claude-commands.md`
- `docs/handoffs.md`
- `docs/architecture.md`
- `docs/writing-specs.md`
- `AGENTS.md`, `CLAUDE.md`, `README.md`
- `docs/design/` for local screenshots and notes
- Bitanga overlay copy after the template change; set Bitanga `design.url` to the local Next.js dev server

## Interfaces

- Config:

```json
"design": {
  "enabled": true,
  "url": "http://localhost:3000",
  "pages": ["/"],
  "output": "docs/design"
}
```

- Shell: `./scripts/harness.sh design ["idea"]`
- Claude Code: `/design <idea>`
- Artifacts:
  - `docs/design/screenshots/<page>-<viewport>.png`
  - `docs/design/DESIGN_REVIEW.md`

## Constraints

- Run only against a running dev server URL.
- Capture at least a desktop viewport. Include a mobile viewport if the screenshot runner can do it without extra product setup.
- Do not use the a11y fixture page as a design target.
- Do not edit application code.
- Do not write `docs/specs/<slug>.md` in the design step.
- Keep screenshots and notes local when `installMode` is `local`.
- Do not edit `.claude/settings.json`, overlays, hooks, or Docker security gate files.
- Overlay must copy the new design harness files with the rest of the local overlay.

## Acceptance checks

- [ ] `harness.config.json` can name a running URL and pages
- [ ] `./scripts/harness.sh design` writes screenshots and `docs/design/DESIGN_REVIEW.md` when the URL is reachable
- [ ] The command fails clearly when the URL is missing or the server is down
- [ ] `/design` tells Claude Code to show the screenshots, propose changes, and stop before any spec
- [ ] `/explore` for UI work points to `/design` first
- [ ] Design artifacts stay untracked on a local overlay such as Bitanga
- [ ] `./scripts/harness.sh gates` still passes

## Out of scope

- Design review after implementation
- Built HTML or static export as the design target
- Changing Bitanga application UI
- Replacing the a11y gate
- Committing screenshots to an app remote

## Open questions

- None. The user chose: visual design harness, before the spec only, screenshots plus written proposed changes, running dev server URL.
