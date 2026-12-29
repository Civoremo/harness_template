---
name: harness-handoff
description: Coordinate multi-harness work through harness.config.json, specs, local reference briefs, worktrees, and gate reports. Use when adopting this template, planning features, spawning builders, or routing failed checks.
---

# Harness handoff

Read `harness.config.json`, `docs/handoffs.md`, and `docs/references/handoffs.md`.

## Sequence

1. Confirm the project profile: `general` or `federal`, and `installMode`: `local` or `shared`.
2. Hub explores the idea and asks clarifying questions first. Scaffold and complete `docs/specs/<feature>.md` only after those questions are answered. Use Claude Code commands in `docs/claude-commands.md`. Do not implement until the spec is approved.
3. If a needed reference brief is stale, refresh `docs/references/` from the official source and update `reviewedOn`.
4. Create worktrees with `./scripts/harness.sh worktree add <role>`.
5. Builders implement only their spec slice and read the local briefs named by the profile.
6. Run `./scripts/harness.sh gates`.
7. On failure, send the report summary back to the owning builder.

## Context to pass

- Spec path
- Target directories
- Profile and enabled skills
- Reference brief paths
- Diff summary
- Gate report path

Do not pass the entire repository or another harness's full transcript.

If `installMode` is `local`, keep harness files untracked and commit only application changes.
