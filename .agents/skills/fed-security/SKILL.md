---
name: fed-security
description: Apply federal secure-engineering constraints from the local NIST 800-53 5.2.0, SSDF, and FIPS 140-3 brief. Use when harness.config.json enables federalConstraints, or when changing dependencies, crypto, headers, CI, containers, or security evidence.
---

# Federal engineering constraints

Read `docs/references/federal-constraints.md` first.

Use this skill when the active profile enables `federalConstraints`, or when the spec says the system is federal.

## Defaults

- Commit lockfiles for every package manifest in the repo.
- Follow SSDF 1.1. Treat SSDF 1.2 as draft unless the agency adopted it.
- Use FIPS 140-3 validated modules when the ATO requires cryptographic protection.
- Set CSP, HSTS, and content-type protections on deployed web apps.
- Run `./scripts/harness.sh gates security` after dependency or auth changes.
- Map serious findings to the project's 800-53 control set during human review.

## Secrets and crypto

- Keep secrets out of git, logs, and client bundles.
- Use platform TLS. Do not invent cryptography.
- Confirm model-endpoint authorization before handling CUI or non-public agency code.
