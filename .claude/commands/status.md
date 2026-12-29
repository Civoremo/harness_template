---
description: Show harness status, profile, install mode, and whether git add would stage harness files.
---

Run `./scripts/harness.sh status` and `./scripts/harness.sh config`.

Summarize:

- project root
- profile
- installMode
- git branch state
- whether harness paths are tracked
- whether `git add .` would stage harness files

If `installMode` is `local` and harness files would be staged, run `./scripts/harness.sh hide` and check again.
