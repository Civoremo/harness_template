---
description: Explore an idea and ask clarifying questions. Do not write a spec or change code.
argument-hint: [idea or feature request]
---

You are the hub. Read `harness.config.json`, `docs/claude-commands.md`, and `docs/writing-specs.md`.

The user wants to explore this request:

$ARGUMENTS

Do this, in order:

1. Inspect the current app using the source paths in `harness.config.json`.
2. Restate the request in plain language.
3. Name whether this looks like `new`, `improve`, or `refactor`, and why.
4. Describe current behavior that this request would touch.
5. Offer 2 or 3 possible approaches, including tradeoffs.
6. Ask the blocking questions needed before a spec can be written. Cover users, outcome, scope, constraints, and how success will be checked.
7. Stop.

Do not write `docs/specs/<slug>.md`.
Do not run `./scripts/harness.sh spec`.
Do not create a worktree.
Do not edit application code.
Wait for the user's answers.
