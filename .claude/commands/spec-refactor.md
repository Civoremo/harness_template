---
description: Write a refactor spec after questions are answered. Preserve user-facing behavior unless asked otherwise.
argument-hint: [slug] [summary]
---

You are the hub. Read `harness.config.json`, `docs/claude-commands.md`, and `.agents/skills/write-spec/SKILL.md`.

Request:

$ARGUMENTS

Kind: `refactor`

1. If blocking questions remain, ask them and stop. Do not write a spec yet.
2. If the idea has not been explored in this session, inspect the current structure, summarize options, ask questions, and stop.
3. When the questions are answered, or the user says to proceed with stated assumptions, run:
   `./scripts/harness.sh spec refactor <slug> "<summary>"`
4. Complete `docs/specs/<slug>.md`. Preserve user-facing behavior unless the user asked to change it.
5. Leave open questions that still block implementation.
6. Stop. Do not implement. Wait for the user to approve the spec.

If `installMode` is `local`, keep the spec untracked.
