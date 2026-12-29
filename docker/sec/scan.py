#!/usr/bin/env python3
"""Read-only defensive scan for secrets, risky patterns, and lockfile gaps."""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

SKIP_DIRS = {
    ".git",
    "node_modules",
    ".venv",
    "venv",
    "__pycache__",
    ".next",
    "dist",
    "build",
    "out",
    ".harness",
}

LOCKFILES_JS = ("package-lock.json", "pnpm-lock.yaml", "yarn.lock", "bun.lockb")
LOCKFILES_PY = ("uv.lock", "poetry.lock", "Pipfile.lock", "requirements.lock")

SECRET_PATTERNS = [
    ("aws-access-key", re.compile(r"AKIA[0-9A-Z]{16}")),
    ("private-key", re.compile(r"BEGIN (RSA |OPENSSH |EC )?PRIVATE KEY")),
    ("generic-secret-assign", re.compile(r"(?i)(api[_-]?key|secret|password)\s*=\s*['\"][^'\"]{8,}['\"]")),
]

CODE_PATTERNS = [
    ("python-debug-true", re.compile(r"debug\s*=\s*True"), {".py"}),
    ("python-eval", re.compile(r"\beval\("), {".py"}),
    ("python-pickle-load", re.compile(r"pickle\.loads?\("), {".py"}),
    ("tls-verify-disabled", re.compile(r"verify\s*=\s*False"), {".py"}),
    ("js-dangerously-set-html", re.compile(r"dangerouslySetInnerHTML"), {".js", ".jsx", ".ts", ".tsx"}),
]


def load_config(root: Path) -> dict:
    path = root / "harness.config.json"
    if not path.exists():
        return {}
    return json.loads(path.read_text(encoding="utf-8"))


def iter_files(root: Path):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [name for name in dirnames if name not in SKIP_DIRS]
        for filename in filenames:
            yield Path(dirpath) / filename


def add_finding(findings, severity, rule, path, detail):
    findings.append(
        {
            "severity": severity,
            "rule": rule,
            "path": str(path),
            "detail": detail,
        }
    )


def scan_files(root: Path, findings: list[dict]) -> None:
    for path in iter_files(root):
        if path.suffix.lower() not in {".py", ".js", ".jsx", ".ts", ".tsx", ".env", ".json", ".yml", ".yaml", ".toml", ".md", ".txt"}:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        rel = path.relative_to(root)
        if path.name.startswith(".env") and path.name != ".env.example":
            add_finding(findings, "high", "dotenv-present", rel, "Environment file is present in the tree")
        for rule, pattern in SECRET_PATTERNS:
            if pattern.search(text):
                add_finding(findings, "critical", rule, rel, "Possible hardcoded secret")
        for rule, pattern, suffixes in CODE_PATTERNS:
            if path.suffix.lower() in suffixes and pattern.search(text):
                add_finding(findings, "high", rule, rel, "Risky code pattern")


def check_lockfiles(root: Path, findings: list[dict]) -> None:
    for path in iter_files(root):
        rel = path.relative_to(root)
        parent = path.parent
        if "docker" in rel.parts:
            continue
        if path.name == "package.json" and not any((parent / name).exists() for name in LOCKFILES_JS):
            add_finding(findings, "medium", "missing-js-lockfile", rel, "JavaScript lockfile is missing")
        if path.name in {"requirements.txt", "pyproject.toml"} and not any((parent / name).exists() for name in LOCKFILES_PY):
            if not any((root / name).exists() for name in LOCKFILES_PY):
                add_finding(findings, "medium", "missing-python-lockfile", rel, "Python lockfile is missing")


def python_scan_targets(root: Path, cfg: dict) -> list[str]:
    configured = []
    paths = cfg.get("paths") or {}
    for key in ("source", "backend"):
        configured.extend(paths.get(key) or [])
    existing = [item for item in configured if (root / item).exists()]
    return existing or ["."]


def run_optional(cmd: list[str], cwd: Path) -> dict | None:
    try:
        proc = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, check=False)
    except FileNotFoundError:
        return None
    return {"command": cmd, "returncode": proc.returncode, "stdout": proc.stdout[-4000:], "stderr": proc.stderr[-2000:]}


def write_markdown(path: Path, report: dict) -> None:
    lines = [
        "# Security review",
        "",
        f"- Generated: {report['generatedAt']}",
        f"- Profile: {report.get('profile', 'general')}",
        f"- Result: {'FAIL' if report['summary']['failed'] else 'PASS'}",
        f"- Critical: {report['summary']['critical']}",
        f"- High: {report['summary']['high']}",
        f"- Medium: {report['summary']['medium']}",
        "",
        "## Findings",
        "",
    ]
    if not report["findings"]:
        lines.append("No findings from the bundled defensive checks.")
    else:
        lines.append("| Severity | Rule | Path | Detail |")
        lines.append("| --- | --- | --- | --- |")
        for item in report["findings"]:
            lines.append(f"| {item['severity']} | {item['rule']} | `{item['path']}` | {item['detail']} |")
    lines.extend(
        [
            "",
            "## Notes",
            "",
            "This gate is a defensive local scan. It does not replace a human review or an ATO control assessment.",
            "",
        ]
    )
    path.write_text("\n".join(lines), encoding="utf-8")


def main() -> int:
    if len(sys.argv) != 4:
        print("usage: scan.py <root> <json-report> <md-report>", file=sys.stderr)
        return 2

    root = Path(sys.argv[1]).resolve()
    json_path = Path(sys.argv[2])
    md_path = Path(sys.argv[3])
    cfg = load_config(root)
    findings: list[dict] = []
    scan_files(root, findings)
    check_lockfiles(root, findings)

    extras = []
    bandit_targets = python_scan_targets(root, cfg)
    bandit = run_optional(["bandit", "-q", "-r", *bandit_targets], root)
    if bandit:
        extras.append({"tool": "bandit", **bandit})
        if bandit["returncode"] not in (0, None):
            findings.append(
                {
                    "severity": "high",
                    "rule": "bandit",
                    "path": ",".join(bandit_targets),
                    "detail": "Bandit reported issues; see extras",
                }
            )

    summary = {
        "critical": sum(1 for item in findings if item["severity"] == "critical"),
        "high": sum(1 for item in findings if item["severity"] == "high"),
        "medium": sum(1 for item in findings if item["severity"] == "medium"),
        "low": sum(1 for item in findings if item["severity"] == "low"),
    }
    summary["failed"] = summary["critical"] > 0 or summary["high"] > 0

    report = {
        "generatedAt": datetime.now(timezone.utc).isoformat(),
        "profile": cfg.get("profile", "general"),
        "summary": summary,
        "findings": findings,
        "extras": extras,
    }
    json_path.parent.mkdir(parents=True, exist_ok=True)
    json_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    write_markdown(md_path, report)
    print(f"wrote {json_path} and {md_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
