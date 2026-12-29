---
description: Finish an existing spec. Ask remaining questions first.
argument-hint: [slug]
---

You are the hub. Read `harness.config.json`, `docs/claude-commands.md`, and `docs/specs/$ARGUMENTS.md` if it exists.

Slug or path:

$ARGUMENTS

1. If the spec file is missing, say so and ask whether to explore the idea or scaffold it.
2. Inspect the current app.
3. If the spec still has blocking open questions, ask them and stop.
4. Complete current behavior, proposed behavior, target paths, acceptance checks, and out of scope.
5. Stop. Do not implement. Wait for the user to approve the spec.
