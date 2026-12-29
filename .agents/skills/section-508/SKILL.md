---
name: section-508
description: Apply Section 508, ICT Testing Baseline, and WCAG checks using the local Section 508 brief. Use when building or testing UI, documents, or accessibility reports, especially under the federal profile.
---

# Section 508 and WCAG

Read `docs/references/section-508.md` first.

## Standards to apply

- Binding baseline: Revised 508 Standards with WCAG 2.0 Level A and AA.
- Working target for USWDS projects: WCAG 2.1 AA.
- Testing coverage: ICT Testing Baseline for Web 3.1, plus manual or Trusted Tester methods when the agency requires them.

## Testing

- Automated axe or fallback scans are incomplete evidence.
- Check keyboard access, names/roles, labels, contrast, reading order, and alt text.
- Write automated output to `docs/compliance/a11y-report.json`.
- Do not claim Section 508 conformance from a green automated scan.

## Checklist

- Page language, title, skip link, and landmarks
- Native controls or complete keyboard support
- Visible labels and text errors
- Text alternatives for images and media
- Status updates available to assistive technology
