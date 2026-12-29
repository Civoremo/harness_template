#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
# shellcheck source=scripts/lib.sh
source "${ROOT}/scripts/lib.sh"
ensure_compliance_dir

JSON_REPORT="${COMPLIANCE_DIR}/security-report.json"
MD_REPORT="${COMPLIANCE_DIR}/SECURITY_REVIEW.md"

run_docker() {
  have docker || return 1
  docker compose -f "${ROOT}/docker/docker-compose.sec.yml" run --rm security
}

run_local() {
  python3 "${ROOT}/docker/sec/scan.py" "$ROOT" "$JSON_REPORT" "$MD_REPORT"
}

if run_docker; then
  echo "security gate completed via Docker"
else
  echo "Docker security gate unavailable; using local fallback" >&2
  run_local
fi

python3 - "$JSON_REPORT" <<'PY'
import json, sys
path = sys.argv[1]
with open(path, encoding="utf-8") as fh:
    report = json.load(fh)
failed = report.get("summary", {}).get("failed", False)
high = report.get("summary", {}).get("high", 0)
critical = report.get("summary", {}).get("critical", 0)
print(f"security critical={critical} high={high} failed={failed}")
sys.exit(1 if failed else 0)
PY
