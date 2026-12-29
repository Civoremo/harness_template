---
description: Show harness status, Claude plan and login, and whether git add would stage harness files.
---

Run `./scripts/harness.sh status` and `./scripts/harness.sh config`.

Summarize:

- project root
- profile
- installMode
- git branch state
- whether harness paths are tracked
- whether `git add .` would stage harness files
- Claude Code installed or not
- Claude login method
- Claude plan, such as Pro, Max, Ultra, Team, or Enterprise
- billing path: subscription usage, API pay-as-you-go, or cloud provider
- whether `ANTHROPIC_API_KEY` is set
- sign-in expiry if shown

If `installMode` is `local` and harness files would be staged, run `./scripts/harness.sh hide` and check again.

Do not print API keys or tokens. If Claude Code is not logged in, say so and tell the user to run `claude auth login`.
