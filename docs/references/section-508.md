# Section 508 reference brief

- Reviewed: 2026-12-29
- Binding technical standard: Revised 508 Standards, including WCAG **2.0 Level A and AA** for web content and software UI
- Official program site: https://www.section508.gov/
- Access Board ICT standards: https://www.access-board.gov/ict/

## Legal baseline vs working targets

The Revised 508 Standards incorporate WCAG 2.0 Level A and AA by reference (36 CFR Part 1194, E205.4 / E207.2). As of this review, WCAG 2.1 and 2.2 are not the incorporated legal text.

Working targets used by federal teams:

- USWDS targets WCAG 2.1 AA
- OMB M-24-08 requires conformance to the Access Board Section 508 standards unless an exception applies, and tells agencies to build accessibility in from the start of design and development
- Meeting WCAG 2.1 AA or 2.2 AA also satisfies the WCAG 2.0 AA baseline because later versions are supersets

Sources:

- https://www.access-board.gov/ict/
- M-24-08: https://www.whitehouse.gov/wp-content/uploads/2023/12/M-24-08-Strengthening-Digital-Accessibility-and-the-Management-of-Section-508-of-the-Rehabilitation-Act.pdf

## What must be tested

Section508.gov describes a testing lifecycle: plan, scope, test, remediate, monitor. Methods are automated, manual, and hybrid.

Automated tools catch a subset of failures. They do not prove Section 508 conformance.

Use:

- ICT Testing Baseline for Web, version 3.1 (2024-04-01): https://ictbaseline.access-board.gov/web-baselines/
- ICT Testing Baseline for Electronic Documents, version 1.0 (2024-09-30)
- DHS Trusted Tester process. Section508.gov listed Trusted Tester for Web Certification **5.1.3** as available on the review date. Agencies that adopt Trusted Tester accept results from certified testers.

The Baseline is tool-agnostic. It defines what must be tested. It is not itself a test procedure. Baseline tests map to Section 508 / WCAG 2.0, and they cite WCAG 2.2 Understanding articles for clearer explanations.

## Design and development duties from M-24-08

- Conform to Section 508 standards when designing or developing ICT, unless an exception applies
- Include accessibility from research and prototyping through deployment and maintenance
- Test comprehensively before deployment
- Prefer interoperability with commonly used assistive technology
- Monitor accessibility after deployment
- Include accessibility in existing governance points such as ATO, SDLC gates, and release approval

FY26 governmentwide assessment notes that testing and remediation remain weak spots, and that common defects include reading order, alternative text, and color contrast.

## Evidence this harness can stage

- Automated report: `docs/compliance/a11y-report.json`
- Manual keyboard notes
- Assistive-technology notes
- Baseline or Trusted Tester results when the agency requires them
- ACR/VPAT when acquisition or program review requires it

Do not mark a change "508 compliant" from a green automated scan alone.

## Useful official tools

- ANDI
- Accessibility Requirements Tool (ART)
- ACR Editor / VPAT-based ACR workflow
