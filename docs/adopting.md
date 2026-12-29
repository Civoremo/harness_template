# Adopting this template

Use this harness for any new project. Federal, USWDS, and Section 508 rules stay available, and they activate only when the project profile needs them.

## 1. Configure the project

Edit `harness.config.json`:

```json
{
  "projectName": "my-app",
  "profile": "general",
  "paths": {
    "source": ["src"],
    "frontend": ["src"],
    "backend": []
  },
  "a11y": {
    "targets": ["dist/index.html"]
  }
}
```

Set `"profile": "federal"` for agency work that needs USWDS, Section 508, and federal constraints.

## 2. Keep reference briefs local

Builders should read:

- `docs/references/uswds.md`
- `docs/references/section-508.md`
- `docs/references/auth-hardening.md`
- `docs/references/federal-constraints.md`
- `docs/references/handoffs.md`

Hub research refreshes those files from the official URLs in `docs/references/SOURCES.md` and updates `references.reviewedOn`.

## 3. Match the real stack

The harness does not require Next.js, FastAPI, or a monorepo. Point `paths` at whatever this repo uses: `app/`, `web/`, `cmd/`, `server/`, and so on.

Worktree roles are names, not frameworks:

```bash
./scripts/harness.sh worktree add app
./scripts/harness.sh worktree add ui
```

## 4. Run gates against this project

The a11y gate uses `a11y.targets`, then common build outputs, then `fixtures/a11y/index.html`.

The security gate walks the repository, checks lockfiles next to manifests, and writes reports under `docs/compliance/`.
