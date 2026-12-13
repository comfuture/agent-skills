#!/usr/bin/env bash
set -euo pipefail

usage() {
  cat <<'USAGE'
Usage: scripts/export-from-codex.sh [--dry-run] [--no-agents] [skill ...]

Copy skills from $CODEX_HOME/skills (default $HOME/.codex/skills) back to their
existing plugins/*/skills/<name> directories. With no skill arguments, export
the names listed in managed-skills.txt. If the list is missing, discover
plugins/*/skills/*/SKILL.md. Each name must belong to exactly one plugin.

Options:
  --dry-run     Print planned writes without changing files.
  --no-agents   Do not copy $CODEX_HOME/AGENTS.md to repository AGENTS.md.
  -h, --help    Show this help.
USAGE
}

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
source "$repo_root/scripts/plugin-skills.sh"
codex_home="${CODEX_HOME:-$HOME/.codex}"
dry_run=0
copy_agents=1
skills=()

while [[ $# -gt 0 ]]; do
  case "$1" in
    --dry-run)
      dry_run=1
      ;;
    --no-agents)
      copy_agents=0
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    --)
      shift
      while [[ $# -gt 0 ]]; do
        skills+=("$1")
        shift
      done
      break
      ;;
    -*)
      echo "Unknown option: $1" >&2
      usage >&2
      exit 2
      ;;
    *)
      skills+=("$1")
      ;;
  esac
  shift
done

sync_dir() {
  local src="$1"
  local dst="$2"

  if [[ "$dry_run" -eq 1 ]]; then
    echo "Would export $src/ -> $dst/"
    return
  fi

  mkdir -p "$dst"
  rsync -a --checksum --delete "$src/" "$dst/"
}

if [[ "${#skills[@]}" -eq 0 ]]; then
  discover_skills
fi
resolve_plugin_skills
for skill in "${skills[@]}"; do
  manifest="$codex_home/skills/$skill/SKILL.md"
  if [[ ! -f "$manifest" || -L "$manifest" ]]; then
    echo "Missing or symlinked local skill manifest: $manifest" >&2
    exit 1
  fi
done

if [[ "$copy_agents" -eq 1 && -f "$codex_home/AGENTS.md" ]]; then
  if [[ "$dry_run" -eq 1 ]]; then
    echo "Would export $codex_home/AGENTS.md -> $repo_root/AGENTS.md"
  else
    install -m 0644 "$codex_home/AGENTS.md" "$repo_root/AGENTS.md"
  fi
fi

for directory in "${plugin_skills[@]}"; do
  sync_dir "$codex_home/skills/${directory##*/}" "$directory"
done
