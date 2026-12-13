#!/usr/bin/env bash
set -euo pipefail

usage() {
  cat <<'USAGE'
Usage: scripts/install.sh [--dry-run] [--no-agents] [skill ...]

Copy skills from plugins/*/skills into $CODEX_HOME/skills, defaulting to
$HOME/.codex/skills. With no skill arguments, install the names listed in
managed-skills.txt and archive recognizable retired managed skills outside the
discovery directory. If the list is missing, discover plugins/*/skills/*/SKILL.md.
Each skill name must belong to exactly one plugin.

Options:
  --dry-run     Print planned writes without changing files.
  --no-agents   Do not copy repository AGENTS.md to $CODEX_HOME/AGENTS.md.
  -h, --help    Show this help.
USAGE
}

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
source "$repo_root/scripts/plugin-skills.sh"
codex_home="${CODEX_HOME:-$HOME/.codex}"
dry_run=0
copy_agents=1
managed_install=0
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

  if [[ ! -d "$src" ]]; then
    echo "Missing source directory: $src" >&2
    exit 1
  fi

  if [[ "$dry_run" -eq 1 ]]; then
    echo "Would sync $src/ -> $dst/"
    return
  fi

  mkdir -p "$dst"
  rsync -a --checksum --delete "$src/" "$dst/"
}

is_legacy_issue_creator() {
  local legacy_dir="$1"
  local skill_file="$legacy_dir/SKILL.md"

  [[ -f "$skill_file" ]] || return 1
  grep -Eq -- '^name:[[:space:]]*issue-creator[[:space:]]*$' "$skill_file" || return 1
  grep -Fq -- '# Issue Creator' "$skill_file" || return 1
  grep -Fq -- 'Create high-quality GitHub issues or issue drafts from repository evidence' "$skill_file" || return 1
  [[ -f "$legacy_dir/references/checklist.md" ]] || return 1
  [[ -f "$legacy_dir/references/issue-structure.md" ]] || return 1
  [[ -f "$legacy_dir/references/research-and-evidence.md" ]] || return 1
}

next_retired_destination() {
  local retired_root="$codex_home/retired-skills"
  local destination="$retired_root/issue-creator"
  local suffix=1

  while [[ -e "$destination" || -L "$destination" ]]; do
    destination="$retired_root/issue-creator.$suffix"
    suffix=$((suffix + 1))
  done
  printf '%s\n' "$destination"
}

archive_legacy_issue_creator() {
  local legacy_dir="$codex_home/skills/issue-creator"
  local destination

  if [[ ! -e "$legacy_dir" && ! -L "$legacy_dir" ]]; then
    return
  fi
  if ! is_legacy_issue_creator "$legacy_dir"; then
    echo "Preserving unrecognized skill directory $legacy_dir/; migrate it manually if appropriate." >&2
    return
  fi

  destination="$(next_retired_destination)"
  if [[ "$dry_run" -eq 1 ]]; then
    echo "Would archive retired managed skill $legacy_dir/ -> $destination/"
    return
  fi

  mkdir -p "$(dirname "$destination")"
  mv -- "$legacy_dir" "$destination"
  echo "Archived retired managed skill $legacy_dir/ -> $destination/"
}

if [[ "${#skills[@]}" -eq 0 ]]; then
  managed_install=1
  discover_skills
fi
resolve_plugin_skills
for skill in "${skills[@]}"; do
  if [[ -L "$codex_home/skills/$skill" ]]; then
    echo "Refusing symlinked install destination: $codex_home/skills/$skill" >&2
    exit 1
  fi
done

if [[ "$copy_agents" -eq 1 && -f "$repo_root/AGENTS.md" ]]; then
  if [[ "$dry_run" -eq 1 ]]; then
    echo "Would install $repo_root/AGENTS.md -> $codex_home/AGENTS.md"
  else
    mkdir -p "$codex_home"
    install -m 0644 "$repo_root/AGENTS.md" "$codex_home/AGENTS.md"
  fi
fi

if [[ "$dry_run" -eq 0 ]]; then
  mkdir -p "$codex_home/skills"
fi

if [[ "$managed_install" -eq 1 ]]; then
  for skill in "${skills[@]}"; do
    if [[ "$skill" != "gh-create-issue" ]]; then
      continue
    fi

    archive_legacy_issue_creator
    break
  done
fi

for directory in "${plugin_skills[@]}"; do
  sync_dir "$directory" "$codex_home/skills/${directory##*/}"
done
