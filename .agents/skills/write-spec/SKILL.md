---
name: write-spec
description: Explore an idea, ask clarifying questions, then write or complete a local feature spec. Use when the user asks to plan, spec, improve, or refactor before any implementation.
---

# Write a spec

Do this in the hub checkout. Do not implement during spec writing.

## Ask first

Before writing or scaffolding a spec:

1. Read `harness.config.json`, `docs/writing-specs.md`, and `docs/claude-commands.md`.
2. Inspect the current source paths from config.
3. Restate the request and whether it is `new`, `improve`, or `refactor`.
4. Offer alternatives when more than one approach is reasonable.
5. Ask blocking questions about users, outcome, scope, constraints, and acceptance checks.
6. Stop and wait.

Write a spec only after the user answers, or after they say to proceed with stated assumptions.

## Then write

1. Scaffold if needed:
   - `./scripts/harness.sh spec new <slug> "<summary>"`
   - `./scripts/harness.sh spec improve <slug> "<summary>"`
   - `./scripts/harness.sh spec refactor <slug> "<summary>"`
2. Complete `docs/specs/<slug>.md`:
   - current behavior
   - proposed behavior
   - target paths
   - acceptance checks
   - out of scope
3. Stop. Wait for the user to approve the spec before creating a worktree or editing application code.

## Kind rules

- `new`: add a capability that does not exist yet.
- `improve`: change an existing feature's behavior or quality.
- `refactor`: improve structure and keep user-facing behavior the same unless the spec says otherwise.

If `installMode` is `local`, keep the spec untracked.
