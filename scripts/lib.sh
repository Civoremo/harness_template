#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
COMPLIANCE_DIR="${ROOT}/docs/compliance"
CONFIG_PY="${ROOT}/scripts/config.py"

die() {
  echo "error: $*" >&2
  exit 1
}

have() {
  command -v "$1" >/dev/null 2>&1
}

repo_name() {
  basename "$ROOT"
}

worktree_path() {
  local role="$1"
  echo "$(dirname "$ROOT")/$(repo_name)-wt-${role}"
}

ensure_compliance_dir() {
  mkdir -p "$COMPLIANCE_DIR"
}

cfg() {
  python3 "$CONFIG_PY" "$@"
}
