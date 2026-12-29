# Adopting this template

Use this harness for a new repo or an existing one. Federal, USWDS, and Section 508 rules stay available, and they activate only when the project profile needs them.

## Existing project, local only

This is the default for an already built app. The harness stays on your machine and is not pushed.

```bash
git clone git@github.com:Civoremo/harness_template.git
./harness_template/scripts/overlay.sh /path/to/existing-repo --local
```

Then edit `/path/to/existing-repo/harness.config.json` so `paths` and `a11y.targets` match that app.

See [Local-only overlay](local-only.md).

## Existing project, shared with the team

```bash
./harness_template/scripts/overlay.sh /path/to/existing-repo --shared
```

Review the copied files, then commit them if the team wants the harness in the repository.

## New project

1. Use this template as the repo root, or copy it in.
2. Edit `harness.config.json`:
   - `profile`: `general` or `federal`
   - `paths.source`: the directories this project actually uses
   - `a11y.targets`: a built HTML file, a running `http://` or `https://` URL, or leave discovery on
3. Put application code in `src/` or the paths you configured.

## Configure the project

```json
{
  "projectName": "my-app",
  "installMode": "local",
  "profile": "general",
  "paths": {
    "source": ["src"],
    "frontend": ["src"],
    "backend": []
  },
  "a11y": {
    "targets": ["http://localhost:3000"]
  }
}
```

Set `"profile": "federal"` for agency work that needs USWDS, Section 508, and federal constraints.

## Keep reference briefs local

Builders should read:

- `docs/references/uswds.md`
- `docs/references/section-508.md`
- `docs/references/auth-hardening.md`
- `docs/references/federal-constraints.md`
- `docs/references/handoffs.md`

Hub research refreshes those files from the official URLs in `docs/references/SOURCES.md` and updates `references.reviewedOn`.

## Match the real stack

The harness does not require Next.js, FastAPI, or a monorepo. Point `paths` at whatever this repo uses: `app/`, `web/`, `cmd/`, `server/`, and so on.

```bash
./scripts/harness.sh worktree add app
./scripts/harness.sh worktree add ui
```

## Explore, then write a spec

Start Claude Code and run `/explore <idea>`. Answer the questions, then write the spec. See [Claude Code commands](claude-commands.md) and [Writing specs](writing-specs.md).

```bash
./scripts/harness.sh spec new <slug> "summary"
./scripts/harness.sh spec improve <slug> "summary"
./scripts/harness.sh spec refactor <slug> "summary"
```

## Run gates

The a11y gate uses `a11y.targets`, then common build outputs, then `fixtures/a11y/index.html`. A target may be a built HTML file or a running URL such as `http://localhost:3000`. If a configured URL cannot be opened, the gate fails and does not scan the fixture.

The security gate walks the repository, checks lockfiles next to manifests, and writes reports under `docs/compliance/`.
