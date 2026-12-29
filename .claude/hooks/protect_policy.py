#!/usr/bin/env python3
"""PreToolUse hook: block writes to harness policy and builder network fetches."""

from __future__ import annotations

import json
import os
import re
import sys


PROTECTED = re.compile(
    r"(\.claude/settings\.json|\.claude/overlays/|\.claude/hooks/|"
    r"docker/sec/|docker/docker-compose\.sec\.yml|docker/docker-compose\.a11y\.yml)"
)


def deny(reason: str) -> None:
    print(
        json.dumps(
            {
                "hookSpecificOutput": {
                    "hookEventName": "PreToolUse",
                    "permissionDecision": "deny",
                    "permissionDecisionReason": reason,
                }
            }
        )
    )


def main() -> int:
    try:
        payload = json.loads(sys.stdin.read() or "{}")
    except json.JSONDecodeError:
        payload = {}

    tool_name = payload.get("tool_name") or ""
    tool_input = payload.get("tool_input") or {}
    file_path = tool_input.get("file_path") or tool_input.get("path") or ""
    command = tool_input.get("command") or ""

    if tool_name in {"Edit", "Write"} and PROTECTED.search(file_path):
        deny(f"Policy and gate configuration files are human-edited. Refusing write to {file_path}.")
        return 0

    if tool_name == "Bash":
        if PROTECTED.search(command) and re.search(r"(rm|mv|cp|tee|sed|perl|python|truncate|>)", command):
            deny("Refusing a shell command that would modify harness policy or gate configuration.")
            return 0
        if os.environ.get("HARNESS_ROLE", "hub") == "builder":
            if re.search(r"(^|\s)(curl|wget|nc|ncat|ssh)\s", command):
                deny("Builder harnesses cannot make outbound network fetches.")
                return 0

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
