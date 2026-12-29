---
description: Run accessibility and security gates and summarize the reports.
argument-hint: [a11y|security|all]
---

Run the harness gates. Default to all if no argument is given.

$ARGUMENTS

Use `./scripts/harness.sh gates` or `./scripts/harness.sh gates a11y` / `security`.

Then read `docs/compliance/a11y-report.json` and `docs/compliance/SECURITY_REVIEW.md` when they exist.

Summarize pass or fail, counts, and the report paths. Do not patch findings in a gate session. If a gate fails, name the likely owning role and the spec path.
