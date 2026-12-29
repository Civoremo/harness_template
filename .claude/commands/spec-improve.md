---
description: Write a spec to improve an existing feature after questions are answered.
argument-hint: [slug] [summary]
---

You are the hub. Read `harness.config.json`, `docs/claude-commands.md`, and `.agents/skills/write-spec/SKILL.md`.

Request:

$ARGUMENTS

Kind: `improve`

1. If blocking questions remain, ask them and stop. Do not write a spec yet.
2. If the idea has not been explored in this session, inspect the current feature, summarize options, ask questions, and stop.
3. When the questions are answered, or the user says to proceed with stated assumptions, run:
   `./scripts/harness.sh spec improve <slug> "<summary>"`
4. Complete `docs/specs/<slug>.md`, including current behavior of the existing feature.
5. Leave open questions that still block implementation.
6. Stop. Do not implement. Wait for the user to approve the spec.

If `installMode` is `local`, keep the spec untracked.
