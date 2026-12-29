# Architecture

## Why split harnesses

Specialist prompts in one session cause context bloat and instruction bleed. Separate harnesses give each job the tools, permissions, and isolation it needs. The hub coordinates through Git and files.

The same split works for a general app and for a federal app. `harness.config.json` selects the profile and paths.

## Four harnesses

### 1. Hub and research

Runs in the main checkout. Responsibilities:

- Set or confirm the project profile
- Refresh `docs/references/` from official sources when needed
- Explore a new, improve, or refactor request, ask clarifying questions, then turn it into a feature spec
- Write architecture and threat-model docs before builders start when the change needs them
- Spawn or instruct builder worktrees
- Route failed gate reports back to the owning builder

### 2. Isolated builders

One Git worktree per slice. Default role: `app`. Optional roles: `ui`, `api`, `auth`, `refactor`, or any project-defined name.

Each builder receives one spec path, the active profile, and target directories from config or the spec.

### 3. Accessibility verification

Runs Playwright plus axe-core when available, otherwise a local HTML fallback. Target discovery is config-driven so the gate works for static sites, SPAs, and server-rendered apps. `a11y.targets` may name a built HTML file or a running `http://` or `https://` URL.

Automated results are incomplete. Manual and assistive-technology checks still belong in the evidence trail when the project requires them.

### 4. Security gate

Walks the repository for secrets, risky patterns, and missing lockfiles. The scan target is read-only in Docker. Findings go to `docs/compliance/`.

## Parallel work

```text
Configure profile and paths
    -> Hub writes spec and refreshes references if needed
        -> worktree app / ui / api / auth
            -> builders implement
                -> a11y gate + security gate
                    -> fail: report returns to owning builder
                    -> pass: reports stay under docs/compliance/
```

## Context budgets

Pass spec path, target directory, profile, reference brief paths, `git diff`, and gate summaries. Do not pass a full repository dump.
