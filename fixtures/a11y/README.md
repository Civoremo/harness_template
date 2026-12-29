# Accessibility fixtures

- `index.html` — passing sample page used when no project HTML target is configured or discovered
- `failing.html` — intentionally broken page for checking that the fallback gate reports violations

Set real targets in `harness.config.json` under `a11y.targets`. Use a built HTML file or a running URL such as `http://localhost:3000`.
