#!/usr/bin/env python3
"""Read harness.config.json for shell scripts."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONFIG_PATH = ROOT / "harness.config.json"


def load() -> dict:
    if not CONFIG_PATH.exists():
        return {}
    return json.loads(CONFIG_PATH.read_text(encoding="utf-8"))


def profile_flags(cfg: dict) -> dict:
    name = cfg.get("profile", "general")
    return (cfg.get("profiles") or {}).get(name, {})


def is_http_url(value: str) -> bool:
    return value.startswith("http://") or value.startswith("https://")


def discover_a11y_target(cfg: dict) -> str:
    a11y = cfg.get("a11y") or {}
    seen: set[str] = set()

    for rel in a11y.get("targets") or []:
        if not rel or rel in seen:
            continue
        seen.add(rel)
        if is_http_url(rel):
            return rel
        path = (ROOT / rel).resolve()
        if path.is_file():
            return str(path)

    candidates: list[str] = []
    for rel in a11y.get("discover") or []:
        candidates.append(rel)
        for source in (cfg.get("paths") or {}).get("source") or []:
            candidates.append(f"{source}/{rel}")
            candidates.append(f"{source}/dist/index.html")
            candidates.append(f"{source}/build/index.html")
            candidates.append(f"{source}/out/index.html")
    fallback = a11y.get("fallback") or "fixtures/a11y/index.html"
    candidates.append(fallback)

    for rel in candidates:
        if not rel or rel in seen:
            continue
        seen.add(rel)
        path = (ROOT / rel).resolve()
        if path.is_file():
            return str(path)
    raise SystemExit("no accessibility target found; set a11y.targets in harness.config.json")


def main() -> int:
    cfg = load()
    cmd = sys.argv[1] if len(sys.argv) > 1 else "dump"
    if cmd == "dump":
        print(json.dumps(cfg, indent=2))
        return 0
    if cmd == "profile":
        print(cfg.get("profile", "general"))
        return 0
    if cmd == "install-mode":
        print(cfg.get("installMode", "local"))
        return 0
    if cmd == "flag":
        flag = sys.argv[2]
        print("true" if profile_flags(cfg).get(flag) else "false")
        return 0
    if cmd == "a11y-enabled":
        enabled = (cfg.get("a11y") or {}).get("enabled", True)
        print("true" if enabled else "false")
        return 0
    if cmd == "a11y-target":
        print(discover_a11y_target(cfg))
        return 0
    if cmd == "roles":
        roles = ((cfg.get("builders") or {}).get("roles")) or ["app"]
        print(" ".join(roles))
        return 0
    raise SystemExit(f"unknown command: {cmd}")


if __name__ == "__main__":
    raise SystemExit(main())
