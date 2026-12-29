#!/usr/bin/env python3
"""Minimal HTML accessibility checks when Playwright/axe are unavailable."""

from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path


class A11yParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.lang = None
        self.has_title = False
        self.has_main = False
        self.has_h1 = False
        self.images_missing_alt = 0
        self.inputs_missing_label = 0
        self.labels_for: set[str] = set()
        self.input_ids: list[str] = []
        self._in_title = False
        self._title_text = ""
        self._label_depth = 0
        self._input_in_label = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        data = {k: (v or "") for k, v in attrs}
        if tag == "html":
            self.lang = data.get("lang") or None
        if tag == "title":
            self._in_title = True
        if tag == "main" or data.get("role") == "main":
            self.has_main = True
        if tag == "h1":
            self.has_h1 = True
        if tag == "img" and "alt" not in data:
            self.images_missing_alt += 1
        if tag == "label":
            self._label_depth += 1
            if data.get("for"):
                self.labels_for.add(data["for"])
        if tag in {"input", "select", "textarea"}:
            input_type = data.get("type", "text")
            if input_type in {"hidden", "submit", "button", "image"}:
                return
            input_id = data.get("id", "")
            aria = data.get("aria-label") or data.get("aria-labelledby")
            if self._label_depth:
                return
            if aria:
                return
            if input_id:
                self.input_ids.append(input_id)
            else:
                self.inputs_missing_label += 1

    def handle_endtag(self, tag: str) -> None:
        if tag == "title":
            self._in_title = False
            self.has_title = bool(self._title_text.strip())
        if tag == "label" and self._label_depth:
            self._label_depth -= 1

    def handle_data(self, data: str) -> None:
        if self._in_title:
            self._title_text += data


def main() -> int:
    if len(sys.argv) != 3:
        print("usage: a11y_fallback.py <html> <report.json>", file=sys.stderr)
        return 2

    html_path = Path(sys.argv[1])
    report_path = Path(sys.argv[2])
    parser = A11yParser()
    parser.feed(html_path.read_text(encoding="utf-8"))

    unlabeled = parser.inputs_missing_label + sum(
        1 for input_id in parser.input_ids if input_id not in parser.labels_for
    )

    checks = [
        ("html-lang", bool(parser.lang), "html element is missing a lang attribute"),
        ("document-title", parser.has_title, "document is missing a title"),
        ("main-landmark", parser.has_main, "page is missing a main landmark"),
        ("heading-one", parser.has_h1, "page is missing an h1"),
        ("image-alt", parser.images_missing_alt == 0, "one or more images are missing alt text"),
        ("form-labels", unlabeled == 0, "one or more form controls are missing labels"),
    ]

    violations = [
        {"id": check_id, "impact": "serious", "help": help_text, "nodes": 1}
        for check_id, ok, help_text in checks
        if not ok
    ]
    passes = len(checks) - len(violations)
    report = {
        "generatedAt": datetime.now(timezone.utc).isoformat(),
        "target": str(html_path),
        "standard": "WCAG 2.1 AA subset (fallback parser; not a full axe run)",
        "summary": {
            "violations": len(violations),
            "passes": passes,
            "incomplete": 1,
        },
        "violations": violations,
        "notes": "Fallback checks only. Run the Docker Playwright + axe-core gate for a fuller automated scan. Manual Section 508 testing is still required.",
    }
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {report_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
