# Reference sources

These briefs were reviewed on **2026-12-29**. They summarize official sources for local agent use. They do not replace the source documents.

Hub research should re-check the source URLs when a project starts, when a gate depends on a version, or when a brief is older than the current release notes.

| Brief | Primary sources |
| --- | --- |
| [USWDS](uswds.md) | https://designsystem.digital.gov/, https://designsystem.digital.gov/llms.txt, https://github.com/uswds/uswds/releases |
| [Section 508](section-508.md) | https://www.access-board.gov/ict/, https://www.section508.gov/, https://ictbaseline.access-board.gov/ |
| [Auth hardening](auth-hardening.md) | https://pages.nist.gov/800-63-4/, https://csrc.nist.gov/pubs/sp/800/63/4/final, https://www.rfc-editor.org/rfc/rfc9700.html |
| [Federal constraints](federal-constraints.md) | https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final, https://csrc.nist.gov/projects/ssdf/publications, https://csrc.nist.gov/projects/cryptographic-module-validation-program |
| [Handoffs](handoffs.md) | Local harness contract in `docs/handoffs.md` |

## Refresh rule

1. Fetch the official page from a hub session.
2. Update the matching brief and the `reviewedOn` date in `harness.config.json`.
3. Keep builder sessions on the local brief. Do not send builders to the open internet for this lookup.
