---
description: Implement an approved spec in a builder worktree. Refuse if the spec is missing or unapproved.
argument-hint: [slug] [role]
---

You are the hub. Read `harness.config.json`, `docs/claude-commands.md`, and `docs/handoffs.md`.

Request:

$ARGUMENTS

1. Find `docs/specs/<slug>.md`. If it is missing, stop and tell the user to run `/explore` and then a spec command.
2. If the spec still has blocking open questions, ask them and stop.
3. If the user has not approved the spec in this session, show a short summary and ask for approval. Stop until they approve.
4. After approval, create the worktree if needed:
   `./scripts/harness.sh worktree add <role>`
   Default role is `app`, or `ui` / `refactor` when that matches the spec.
5. Implement only from the spec, inside the worktree, or run:
   `./scripts/harness.sh build <role> "Implement docs/specs/<slug>.md"`
6. When implementation finishes, tell the user to run `/gates`.

Do not implement from a vague idea with no spec.
