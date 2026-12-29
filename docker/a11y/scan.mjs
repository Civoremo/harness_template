import { chromium } from "playwright";
import AxeBuilder from "@axe-core/playwright";
import { pathToFileURL } from "node:url";
import { writeFileSync, mkdirSync } from "node:fs";
import { dirname, resolve } from "node:path";

const target = process.argv[2];
const reportPath = process.argv[3];

if (!target || !reportPath) {
  console.error("usage: node scan.mjs <html-file-or-url> <report.json>");
  process.exit(2);
}

const url = target.startsWith("http") ? target : pathToFileURL(resolve(target)).href;
const browser = await chromium.launch();
const context = await browser.newContext();
const page = await context.newPage();
await page.goto(url, { waitUntil: "domcontentloaded" });

const results = await new AxeBuilder({ page })
  .withTags(["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "section508"])
  .analyze();

await browser.close();

const report = {
  generatedAt: new Date().toISOString(),
  target: url,
  standard: "WCAG 2.1 AA automated scan with axe-core; Section 508 still requires manual testing",
  summary: {
    violations: results.violations.length,
    passes: results.passes.length,
    incomplete: results.incomplete.length,
  },
  violations: results.violations.map((item) => ({
    id: item.id,
    impact: item.impact,
    help: item.help,
    helpUrl: item.helpUrl,
    nodes: item.nodes.length,
  })),
  notes: "Automated results are incomplete Section 508 evidence.",
};

mkdirSync(dirname(resolve(reportPath)), { recursive: true });
writeFileSync(reportPath, JSON.stringify(report, null, 2) + "\n");
console.log(`wrote ${reportPath}`);
