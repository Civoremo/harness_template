---
name: uswds
description: Implement U.S. Web Design System UI from the local USWDS 3.14 brief and official component markup. Use when harness.config.json enables the federal profile or USWDS, or when editing usa- classes, federal banners, or designsystem.digital.gov patterns.
---

# USWDS

Read `docs/references/uswds.md` first. Use that brief unless the hub has refreshed it.

Enable this skill only when `harness.config.json` sets `uswds` or the `federal` profile, or when the spec explicitly requires USWDS.

## Implementation rules

- Current stable release in the brief: USWDS 3.14.0.
- Use official component markup and class names from https://designsystem.digital.gov/components/overview/
- Prefer tokens and utilities. Customize with Sass settings.
- Do not add a framework wrapper unless the project already uses one.
- On official U.S. government sites, include banner and identifier.
- After markup changes, load the Section 508 skill and run the a11y gate.

## Done when

- The view matches the published component, or the spec records why it is custom.
- Keyboard users can operate every control.
- The project still needs its own accessibility testing. USWDS components are a foundation, not a conformance claim.
