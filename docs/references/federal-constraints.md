# Federal engineering constraints reference brief

- Reviewed: 2026-12-29

These constraints apply when `harness.config.json` uses the `federal` profile, or when a project otherwise handles federal information.

## Control catalog

- NIST SP 800-53 Rev. 5, **Release 5.2.0** (2025-08-27)
- Release 5.2.0 adds SA-24, SA-15(13), and SI-02(07), and revises SI-07(12), with emphasis on software update integrity
- SP 800-53B baselines were reissued for version consistency; NIST reported no baseline content change in that release
- Source: https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final

Map scanner findings to the control set in the system ATO package. Scanner output is evidence input, not authorization.

## Secure software development

- Current final SSDF: **NIST SP 800-218 v1.1** (2022-02-03)
- SSDF v1.2 / SP 800-218 Rev. 1 was still a **draft** as of this review (published for comment 2025-12-17). The draft adds PO.6 Continuous Improvement and PW.10 Robust and Reliable Updates.
- Generative AI profile: SP 800-218A (final 2024-07-26)
- Sources: https://csrc.nist.gov/Pubs/sp/800/218/Final and https://csrc.nist.gov/projects/ssdf/publications

Until 1.2 is final, implement 1.1 practices and treat 1.2 draft practices as forward-looking unless the agency adopts them early.

## Cryptography

- FIPS 140-3 is the current CMVP validation target
- CMVP stated that FIPS 140-2 modules could be used for new systems through **2026-09-21**. After that date they move to the Historical list and are for existing systems only
- If an agency requires cryptographic protection, federal policy treats non-validated cryptography as providing no protection
- Source: https://csrc.nist.gov/projects/cryptographic-module-validation-program/

Use platform TLS and validated modules required by the ATO. Do not invent cryptography.

## Accessibility program duties

OMB M-24-08 requires Section 508 conformance in design, development, procurement, maintenance, and use of ICT, unless an exception applies. Accessibility belongs in SDLC gates and release decisions.

See `docs/references/section-508.md`.

## Data boundary for agent tooling

If the repository contains CUI or non-public agency code, use a model endpoint the organization has authorized for that data. Confirm current authorization with the ISSO. This template does not create that authorization.

## Engineering defaults for the federal profile

- Commit lockfiles
- Pin CI actions and container bases where practical
- Keep secrets out of git, logs, and client bundles
- Set CSP, HSTS, and `X-Content-Type-Options` on deployed web apps
- Run `./scripts/harness.sh gates` before merge
- Keep SBOM / dependency inventory if the ATO package requires it
- Record root cause for serious defects when SI-02(07) or agency policy requires it

## Least privilege for harnesses

- Hub writes specs and reference briefs
- Builders write application code in one worktree
- Gates write reports under `docs/compliance/`
- Policy files stay human-edited
