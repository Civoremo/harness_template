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

overlay_items() {
  local line
  while IFS= read -r line; do
    [[ -n "$line" ]] && printf '%s\n' "$line"
  done < "${ROOT}/scripts/overlay-paths.txt"
}

copy_overlay_into() {
  local dest="$1"
  local item
  while IFS= read -r item; do
    [[ -e "${ROOT}/${item}" ]] || continue
    if [[ -d "${ROOT}/${item}" ]]; then
      mkdir -p "${dest}/${item}"
      rsync -a "${ROOT}/${item}/" "${dest}/${item}/"
    elif [[ ! -e "${dest}/${item}" ]]; then
      cp "${ROOT}/${item}" "${dest}/${item}"
    fi
  done < <(overlay_items)
}

git_exclude_file() {
  local git_dir
  git_dir="$(git -C "$ROOT" rev-parse --git-common-dir)"
  if [[ "$git_dir" != /* ]]; then
    git_dir="${ROOT}/${git_dir}"
  fi
  echo "${git_dir}/info/exclude"
}
