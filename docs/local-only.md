# Local-only overlay

Use this mode when the harness should help local work and stay off GitHub, CI, and production.

Other contributors cloning the app repo should see only application files.

## Install

From the template checkout:

```bash
./scripts/overlay.sh /path/to/existing-repo --local
```

That copies the harness into the app repo and hides it with `.git/info/exclude`. That exclude file is never pushed.

Do not add the harness paths to the app `.gitignore`. A `.gitignore` change would show up on the remote.

Because the overlay is excluded, `git add .` stages application files only. Use `git add -f` only if you intentionally want to track a harness file.

## Daily use

```bash
cd /path/to/existing-repo
./scripts/harness.sh status
# Then in Claude Code: /explore <idea>
./scripts/harness.sh spec new <slug> "summary"
./scripts/harness.sh gates
```

`status` should show a clean app branch if only the overlay is local. Its dry run of `git add .` should list no harness files. It also shows the Claude Code login method, plan, and whether `ANTHROPIC_API_KEY` would switch billing to API usage.

Worktrees do not contain untracked files by default. `./scripts/harness.sh worktree add <role>` copies the local overlay into the new worktree so builders still see skills and config.

## What to commit

Commit and push only application files, such as `src/`, tests, and real dependency changes.

Do not commit:

- `harness.config.json`
- `AGENTS.md`, `CLAUDE.md`
- `.agents/`, `.claude/`, `.cursor/`
- `docs/`, `scripts/`, `docker/`, `fixtures/`
- `.github/workflows/gates.yml`
- gate reports under `docs/compliance/`

Keep commit messages and pull requests about the product change only.

## Shared mode

If a team wants the harness in the repo, use:

```bash
./scripts/overlay.sh /path/to/existing-repo --shared
```

Shared mode is opt-in. Local mode is the default for existing projects.
