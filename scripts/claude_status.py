#!/usr/bin/env python3
"""Print Claude Code login and plan details for harness status. Never print secrets."""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys


PLAN_LABELS = {
    "free": "Free",
    "pro": "Pro",
    "max": "Max",
    "ultra": "Ultra",
    "team": "Team",
    "enterprise": "Enterprise",
}

AUTH_LABELS = {
    "none": "not logged in",
    "claude.ai": "Claude subscription login",
    "oauth_token": "OAuth token",
    "api_key": "API key",
    "api_key_helper": "API key helper",
    "third_party": "third-party cloud provider",
}


def billing_path(data: dict, api_key_set: bool) -> str:
    method = data.get("authMethod") or "none"
    if api_key_set or method in {"api_key", "api_key_helper"}:
        return "API pay-as-you-go"
    if method == "third_party":
        return "cloud provider billing"
    if method in {"claude.ai", "oauth_token"}:
        return "subscription usage"
    return "unknown"


def main() -> int:
    api_key_set = bool(os.environ.get("ANTHROPIC_API_KEY"))
    print("claude:")
    if not shutil.which("claude"):
        print("  installed: no")
        print(f"  ANTHROPIC_API_KEY: {'set' if api_key_set else 'unset'}")
        return 0

    print("  installed: yes")
    try:
        proc = subprocess.run(
            ["claude", "auth", "status"],
            check=False,
            capture_output=True,
            text=True,
        )
    except OSError as exc:
        print(f"  login: unavailable ({exc})")
        return 0

    raw = (proc.stdout or "").strip()
    try:
        data = json.loads(raw) if raw else {}
    except json.JSONDecodeError:
        print("  login: unavailable (could not parse claude auth status)")
        if proc.stderr.strip():
            print(f"  detail: {proc.stderr.strip().splitlines()[0]}")
        return 0

    logged_in = bool(data.get("loggedIn"))
    method = data.get("authMethod") or "none"
    plan = data.get("subscriptionType") or data.get("planTier") or ""
    print(f"  loggedIn: {'yes' if logged_in else 'no'}")
    print(f"  login: {AUTH_LABELS.get(method, method)}")
    if plan:
        print(f"  plan: {PLAN_LABELS.get(str(plan).lower(), plan)}")
    elif method == "claude.ai":
        print("  plan: unknown")
    if data.get("email"):
        print(f"  email: {data['email']}")
    if data.get("orgName"):
        print(f"  organization: {data['orgName']}")
    if data.get("loginExpiresAt"):
        print(f"  sign-in ends: {data['loginExpiresAt']}")
    print(f"  billing: {billing_path(data, api_key_set)}")
    print(f"  ANTHROPIC_API_KEY: {'set' if api_key_set else 'unset'}")
    if api_key_set:
        print("  warning: ANTHROPIC_API_KEY overrides a Claude subscription login")
        print("  warning: claude -p always uses the API key when it is set")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
