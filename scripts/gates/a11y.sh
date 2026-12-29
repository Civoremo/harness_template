#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
# shellcheck source=scripts/lib.sh
source "${ROOT}/scripts/lib.sh"
ensure_compliance_dir

if [[ "$(cfg a11y-enabled)" != "true" ]]; then
  echo "a11y gate disabled in harness.config.json"
  exit 0
fi

REPORT="${COMPLIANCE_DIR}/a11y-report.json"
TARGET_HTML="$(cfg a11y-target)"

run_docker() {
  have docker || return 1
  docker compose -f "${ROOT}/docker/docker-compose.a11y.yml" run --rm a11y \
    "$TARGET_HTML" \
    "/work/docs/compliance/a11y-report.json"
}

run_local() {
  if have node && [[ -d "${ROOT}/docker/a11y/node_modules" ]]; then
    node "${ROOT}/docker/a11y/scan.mjs" "$TARGET_HTML" "$REPORT"
    return
  fi

  if have python3; then
    python3 "${ROOT}/scripts/gates/a11y_fallback.py" "$TARGET_HTML" "$REPORT"
    return
  fi

  die "no a11y runner available; install Docker or Python 3"
}

if run_docker; then
  echo "a11y gate completed via Docker -> $REPORT"
else
  echo "Docker a11y gate unavailable; using local fallback" >&2
  run_local
fi

python3 - "$REPORT" <<'PY'
import json, sys
path = sys.argv[1]
with open(path, encoding="utf-8") as fh:
    report = json.load(fh)
violations = report.get("summary", {}).get("violations", 0)
print(f"a11y target: {report.get('target')}")
print(f"a11y violations: {violations}")
sys.exit(1 if violations else 0)
PY
