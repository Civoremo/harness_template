#!/usr/bin/env bash
# Copy this harness into an existing project.
# Default mode is local: files stay on disk and are hidden with .git/info/exclude.
set -euo pipefail

TEMPLATE="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
MODE="local"
FORCE=0
TARGET=""

usage() {
  cat <<'EOF'
Usage:
  ./scripts/overlay.sh /path/to/existing-repo [--local|--shared] [--force]

  --local   Keep the overlay untracked. Hide it with .git/info/exclude. Default.
  --shared  Copy files for commit/push, including the optional CI workflow.
  --force   Overwrite existing AGENTS.md, CLAUDE.md, or harness.config.json.
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --local) MODE="local"; shift ;;
    --shared) MODE="shared"; shift ;;
    --force) FORCE=1; shift ;;
    -h|--help) usage; exit 0 ;;
    *)
      if [[ -z "$TARGET" ]]; then
        TARGET="$1"
        shift
      else
        usage
        exit 1
      fi
      ;;
  esac
done

[[ -n "$TARGET" ]] || { usage; exit 1; }
TARGET="$(cd "$TARGET" && pwd)"
[[ "$TARGET" != "$TEMPLATE" ]] || { echo "error: target is the template itself" >&2; exit 1; }
EXISTING_CONFIG=""
if [[ -f "$TARGET/harness.config.json" ]]; then
  EXISTING_CONFIG="$(mktemp)"
  cp "$TARGET/harness.config.json" "$EXISTING_CONFIG"
fi
git -C "$TARGET" rev-parse --is-inside-work-tree >/dev/null 2>&1 || {
  echo "error: $TARGET is not a git repository" >&2
  exit 1
}

copy_item() {
  local item="$1"
  local src="$TEMPLATE/$item"
  local dest="$TARGET/$item"
  [[ -e "$src" ]] || return 0

  if [[ -e "$dest" && "$FORCE" -ne 1 ]]; then
    case "$item" in
      AGENTS.md|CLAUDE.md|harness.config.json)
        echo "skip existing $item (use --force to overwrite)"
        return 0
        ;;
    esac
  fi

  if [[ -d "$src" ]]; then
    mkdir -p "$dest"
    rsync -a "$src/" "$dest/"
  else
    mkdir -p "$(dirname "$dest")"
    cp "$src" "$dest"
  fi
  echo "copied $item"
}

while IFS= read -r item; do
  [[ -n "$item" ]] || continue
  copy_item "$item"
done < "$TEMPLATE/scripts/overlay-paths.txt"

if [[ "$MODE" == "shared" ]]; then
  mkdir -p "$TARGET/.github/workflows"
  if [[ ! -e "$TARGET/.github/workflows/gates.yml" || "$FORCE" -eq 1 ]]; then
    cp "$TEMPLATE/.github/workflows/gates.yml" "$TARGET/.github/workflows/gates.yml"
    echo "copied .github/workflows/gates.yml"
  fi
fi

python3 - "$TARGET/harness.config.json" "$MODE" "$EXISTING_CONFIG" "$FORCE" <<'PY'
import json, sys
from pathlib import Path

path = Path(sys.argv[1])
mode = sys.argv[2]
existing_path = sys.argv[3]
force = sys.argv[4] == "1"
cfg = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}

if existing_path and not force:
    existing = json.loads(Path(existing_path).read_text(encoding="utf-8"))
    for key in ("projectName", "profile", "paths", "a11y", "builders"):
        if key in existing:
            cfg[key] = existing[key]

cfg["installMode"] = mode
path.write_text(json.dumps(cfg, indent=2) + "\n", encoding="utf-8")
print(f"set installMode={mode}")
if existing_path:
    Path(existing_path).unlink(missing_ok=True)
PY

chmod +x "$TARGET/scripts/harness.sh" "$TARGET/scripts/overlay.sh" "$TARGET/scripts/gates/"*.sh 2>/dev/null || true

if [[ "$MODE" == "local" ]]; then
  "$TARGET/scripts/harness.sh" hide
  echo
  echo "Local overlay installed in $TARGET"
  echo "Harness files stay on this machine and are hidden from git status."
  echo "git add . will stage application files only."
  echo "Commit and push only application files."
else
  echo
  echo "Shared overlay copied into $TARGET"
  echo "Review the files, then commit them if this repo should carry the harness."
fi
