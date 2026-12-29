# Feature spec: a11y-url-targets

## Kind

- `improve`

## Goal

Make `./scripts/harness.sh gates` scan a configured `http://` or `https://` page instead of the placeholder fixture.

## Current behavior

`scripts/config.py` treats every `a11y.targets` entry as a file path. A URL such as `http://localhost:3000` is skipped because it is not an existing file. Discovery then falls through to `fixtures/a11y/index.html`.

Bitanga already has `"targets": ["http://localhost:3000"]` and the dev server answers on that URL. The latest Bitanga report still names `fixtures/a11y/index.html`.

`docker/a11y/scan.mjs` can open an `http` target. The Python fallback reads a local HTML file only. `docker/docker-compose.a11y.yml` uses `network_mode: none`, so a Docker axe run cannot reach a local dev server.

## Proposed behavior

- If the first usable `a11y.targets` entry is an `http://` or `https://` URL, `config.py a11y-target` returns that URL.
- File targets and discovery keep working as they do now.
- The official gate passes that URL to the Playwright/axe scanner.
- If a URL is configured and the page cannot be opened, the gate fails. It does not silently scan the fixture.
- When only the Python fallback is available, it may fetch the URL HTML and note that client-rendered content is incomplete evidence.
- Docs say `a11y.targets` accepts a built HTML file or a running URL.

## Profile

- `general`
- Enabled skills: accessibility

## User-facing outcome

After setting `a11y.targets` to a running app URL, the official gate report names that URL and describes the real page.

## Target paths

- `scripts/config.py`
- `scripts/gates/a11y.sh`
- `scripts/gates/a11y_fallback.py`
- `docs/adopting.md`
- `docs/architecture.md`
- `fixtures/a11y/README.md`

`scripts/config.py` is not a protected policy file. Agents may edit it.

## Interfaces

- CLI: `python3 scripts/config.py a11y-target`
- Gate: `./scripts/harness.sh gates` and `./scripts/harness.sh gates a11y`
- Config: `harness.config.json` `a11y.targets`

## Constraints

- Keep deny-by-default network rules for builders.
- Do not edit `.claude/settings.json`, overlays, hooks, or Docker gate files in this change unless a later approved follow-up covers `docker/docker-compose.a11y.yml`.
- Automated scans remain incomplete Section 508 evidence.

## Acceptance checks

- [x] With `a11y.targets` set to `http://localhost:3000` and the server running, `python3 scripts/config.py a11y-target` prints that URL
- [x] `./scripts/harness.sh gates a11y` writes a report whose `target` is that URL
- [x] File targets such as `fixtures/a11y/index.html` still scan
- [x] Empty targets still discover built HTML or the fixture
- [x] A configured URL that is not reachable fails the gate instead of scanning the fixture
- [x] Docs describe URL targets

## Out of scope

- Changing Docker compose networking in `docker/docker-compose.a11y.yml`
- Visual design or audit harnesses
- Overlaying Bitanga unless asked
- Claiming Section 508 conformance from the automated result

## Open questions

- None that block the local Playwright path. Docker axe still cannot reach `localhost` until the protected compose file allows network access.
