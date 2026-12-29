#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
# shellcheck source=scripts/lib.sh
source "${ROOT}/scripts/lib.sh"

usage() {
  cat <<'EOF'
Usage:
  ./scripts/harness.sh worktree add <role> [branch]
  ./scripts/harness.sh worktree list
  ./scripts/harness.sh worktree remove <role>
  ./scripts/harness.sh build <role> "<task>"
  ./scripts/harness.sh gates [a11y|security|all]
  ./scripts/harness.sh loop <role> "<task>"
  ./scripts/harness.sh config

Roles are project-defined. Defaults: app, ui, api, auth, refactor.
EOF
}

valid_role() {
  [[ "$1" =~ ^[a-z0-9][a-z0-9-]*$ ]]
}

agent_for_role() {
  case "$1" in
    ui) echo "builder-ui" ;;
    api) echo "builder-api" ;;
    auth) echo "builder-auth" ;;
    refactor) echo "refactorer" ;;
    *) echo "builder" ;;
  esac
}

cmd_worktree_add() {
  local role="${1:-}"
  local branch="${2:-feat/${role}}"
  [[ -n "$role" ]] || die "role required"
  valid_role "$role" || die "role must be lowercase letters, numbers, or hyphens"
  git -C "$ROOT" rev-parse HEAD >/dev/null 2>&1 || die "commit the template before creating worktrees"

  local path
  path="$(worktree_path "$role")"
  if [[ -d "$path" ]]; then
    echo "worktree already exists: $path"
    return 0
  fi

  if git -C "$ROOT" show-ref --verify --quiet "refs/heads/${branch}"; then
    git -C "$ROOT" worktree add "$path" "$branch"
  else
    git -C "$ROOT" worktree add -b "$branch" "$path"
  fi
  echo "created $path on $branch"
}

cmd_worktree_list() {
  git -C "$ROOT" worktree list
}

cmd_worktree_remove() {
  local role="${1:-}"
  [[ -n "$role" ]] || die "role required"
  local path
  path="$(worktree_path "$role")"
  git -C "$ROOT" worktree remove "$path"
}

cmd_build() {
  local role="${1:-}"
  local task="${2:-}"
  [[ -n "$role" && -n "$task" ]] || die "role and task required"
  have claude || die "Claude Code CLI (claude) is not installed"

  local path
  path="$(worktree_path "$role")"
  [[ -d "$path" ]] || die "missing worktree $path; run worktree add first"

  local spec_hint="Read harness.config.json. Implement only the assigned spec for role ${role}. Stay inside this worktree."
  local agent
  agent="$(agent_for_role "$role")"
  (
    cd "$path"
    HARNESS_ROLE=builder claude -p \
      --settings "${ROOT}/.claude/overlays/builder.settings.json" \
      --agent "$agent" \
      "${spec_hint} ${task}"
  )
}

cmd_gates() {
  local which="${1:-all}"
  local status=0

  if [[ "$which" == "all" || "$which" == "a11y" ]]; then
    "${ROOT}/scripts/gates/a11y.sh" || status=1
  fi
  if [[ "$which" == "all" || "$which" == "security" ]]; then
    "${ROOT}/scripts/gates/security.sh" || status=1
  fi
  return "$status"
}

cmd_loop() {
  local role="${1:-}"
  local task="${2:-}"
  [[ -n "$role" && -n "$task" ]] || die "role and task required"
  cmd_build "$role" "$task"
  if cmd_gates all; then
    echo "gates passed"
    return 0
  fi
  echo "gates failed; send docs/compliance reports back to the ${role} builder" >&2
  return 1
}

main() {
  local cmd="${1:-}"
  shift || true
  case "$cmd" in
    worktree)
      local sub="${1:-}"
      shift || true
      case "$sub" in
        add) cmd_worktree_add "$@" ;;
        list) cmd_worktree_list ;;
        remove) cmd_worktree_remove "$@" ;;
        *) usage; exit 1 ;;
      esac
      ;;
    build) cmd_build "$@" ;;
    gates) cmd_gates "$@" ;;
    loop) cmd_loop "$@" ;;
    config) cfg dump ;;
    *) usage; exit 1 ;;
  esac
}

main "$@"
