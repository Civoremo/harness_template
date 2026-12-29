#!/usr/bin/env python3
"""Scaffold a local feature spec from harness.config.json and the current tree."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "harness.config.json"
SPECS = ROOT / "docs" / "specs"
KINDS = {"new", "improve", "refactor"}


def load_config() -> dict:
    if not CONFIG.exists():
        return {}
    return json.loads(CONFIG.read_text(encoding="utf-8"))


def list_source_files(cfg: dict, limit: int = 40) -> list[str]:
    paths = (cfg.get("paths") or {}).get("source") or ["src"]
    found: list[str] = []
    skip = {"node_modules", ".git", ".next", "dist", "docs", "scripts"}
    for rel in paths:
        base = ROOT / rel
        if not base.exists():
            continue
        if base.is_file():
            found.append(rel)
            continue
        for path in sorted(base.rglob("*")):
            if any(part in skip for part in path.parts):
                continue
            if path.is_file():
                found.append(str(path.relative_to(ROOT)))
            if len(found) >= limit:
                return found
    return found


def slugify(value: str) -> str:
    cleaned = "".join(ch.lower() if ch.isalnum() else "-" for ch in value).strip("-")
    while "--" in cleaned:
        cleaned = cleaned.replace("--", "-")
    return cleaned or "feature"


def render(kind: str, slug: str, summary: str, cfg: dict) -> str:
    profile = cfg.get("profile", "general")
    flags = (cfg.get("profiles") or {}).get(profile, {})
    enabled = [name for name, on in flags.items() if on]
    source = (cfg.get("paths") or {}).get("source") or ["src"]
    files = list_source_files(cfg)
    file_lines = "\n".join(f"- `{path}`" for path in files) or "- No source files found yet."
    current = "none" if kind == "new" else "TODO: describe current behavior from the code."
    constraint = (
        "- Preserve user-facing behavior unless this spec says otherwise."
        if kind == "refactor"
        else "- Keep the change inside the target paths."
    )
    return f"""# Feature spec: {slug}

## Kind

- `{kind}`

## Goal

{summary}

## Current behavior

{current}

## Proposed behavior

TODO: describe the intended result after this change.

## Profile

- `{profile}`
- Enabled skills: {", ".join(enabled) or "none"}

## User-facing outcome

TODO: describe what a user can do or notice after this change.

## Target paths

- Configured source roots: {", ".join(f"`{path}`" for path in source)}
- Candidate files:
{file_lines}

## Interfaces

TODO: name routes, components, functions, or data files this change may touch.

## Constraints

{constraint}
- Stay inside the assigned worktree.
- Do not commit harness files when `installMode` is `local`.

## Acceptance checks

- [ ] Unit / integration tests
- [ ] Accessibility checks for changed UI
- [ ] Auth review if login or session code changed
- [ ] Federal / USWDS / Section 508 checks if the profile enables them
- [ ] Existing behavior still works for untouched flows

## Out of scope

TODO: list nearby work this change will not do.

## Open questions

- TODO: list blocking questions for the hub to resolve before implementation.
"""


def main() -> int:
    if len(sys.argv) < 3:
        print(
            'usage: spec.py <new|improve|refactor> <slug> ["summary"]',
            file=sys.stderr,
        )
        return 2

    kind = sys.argv[1]
    slug = slugify(sys.argv[2])
    summary = sys.argv[3] if len(sys.argv) > 3 else slug.replace("-", " ")
    if kind not in KINDS:
        print("kind must be new, improve, or refactor", file=sys.stderr)
        return 2

    SPECS.mkdir(parents=True, exist_ok=True)
    path = SPECS / f"{slug}.md"
    if path.exists():
        print(f"spec already exists: {path}")
        return 0

    path.write_text(render(kind, slug, summary, load_config()), encoding="utf-8")
    print(f"wrote {path}")
    print("Next: ask the hub to complete this spec before any implementation.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
