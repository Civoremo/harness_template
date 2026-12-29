# USWDS reference brief

- Reviewed: 2026-12-29
- Current stable release: **USWDS 3.14.0** (published 2026-08-18)
- Maintainer status on 2026-09-18: 3.14.0 remains the current stable npm release; later repository work had not shipped as a new package
- Package: `@uswds/uswds`
- Official docs: https://designsystem.digital.gov/
- Machine index: https://designsystem.digital.gov/llms.txt

## What USWDS is

USWDS is the U.S. federal design system. It provides framework-independent HTML, CSS, JavaScript, design tokens, utilities, patterns, and page templates. GSA Technology Transformation Services maintains it.

USWDS helps agencies meet federal website standards, including 21st Century IDEA expectations. Using USWDS does **not** by itself make a site Section 508 conformant.

## How to adopt it

Official developer path:

1. Install: https://designsystem.digital.gov/documentation/getting-started/developers/phase-one-install/
2. Compile Sass and assets: https://designsystem.digital.gov/documentation/getting-started/developers/phase-two-compile/
3. Customize through Sass settings: https://designsystem.digital.gov/documentation/getting-started/developers/phase-three-customize/

Use the Node version in USWDS `.nvmrc`. npm is the recommended install method. Direct download is available at https://designsystem.digital.gov/download/.

Browser support follows the 2% rule from analytics.usa.gov. USWDS 3 no longer supports Internet Explorer 11.

## Implementation rules from current docs

- Use the markup and class names on the component page. Hand-written lookalikes lose keyboard behavior and semantics.
- Prefer design tokens and utility classes over raw CSS values.
- Customize with Sass settings. Do not override compiled CSS as the first choice.
- Import only needed packages: https://designsystem.digital.gov/components/packages/
- Do not add a React, Vue, or Angular wrapper unless the project already uses one. Community wrappers are not maintained by the USWDS team.
- After implementation, run the component accessibility tests linked from each component page, plus project-level testing.

## Accessibility target

- Binding Section 508 baseline: WCAG 2.0 Level AA
- USWDS working target: **WCAG 2.1 AA**
- WCAG 2.2 is not the current legal baseline; USWDS aims to meet newer criteria over time
- USWDS published an ACR/VPAT 2.5 for 44 components of USWDS 3.11.0 in May 2025. Project teams still test their own pages.

Source: https://designsystem.digital.gov/documentation/accessibility/

## 3.14.0 changes that affect implementers

From https://github.com/uswds/uswds/releases/tag/v3.14.0:

- Accordion icon position default is `"start"`. Verify zoomed layouts. Per-instance modifiers: `usa-accordion--icon-start`, `usa-accordion--icon-end`.
- Breadcrumbs wrap by default. Old truncation is opt-in with `usa-breadcrumb--truncate`.
- Range slider has a visible hint and stronger border/focus styling. Pull in updated markup.
- Date picker today button uses `aria-current="date"`.
- File input error border uses the `error-dark` token.

## Required federal chrome

On official U.S. government sites, use the banner and identifier components:

- https://designsystem.digital.gov/components/banner/
- https://designsystem.digital.gov/components/identifier/

## Key indexes

- Components: https://designsystem.digital.gov/components/overview/
- Tokens: https://designsystem.digital.gov/design-tokens/
- Patterns: https://designsystem.digital.gov/patterns/
- Templates: https://designsystem.digital.gov/templates/
- Settings: https://designsystem.digital.gov/documentation/settings/
- Website standards: https://designsystem.digital.gov/website-standards/
