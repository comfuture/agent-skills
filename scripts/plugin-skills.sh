# Shared by install.sh and export-from-codex.sh. Keep skill names flat in Codex
# and resolve each one to its existing plugin directory before copying files.
discover_skills() {
  local directory name
  if [[ -f "$repo_root/managed-skills.txt" ]]; then
    while IFS= read -r name || [[ -n "$name" ]]; do
      [[ -z "$name" || "$name" == \#* ]] && continue
      skills+=("$name")
    done < "$repo_root/managed-skills.txt"
    return
  fi

  for directory in "$repo_root"/plugins/*/skills/*; do
    [[ -f "$directory/SKILL.md" ]] || continue
    skills+=("${directory##*/}")
  done
}

resolve_plugin_skills() {
  local name plugin directory match
  plugin_skills=()
  if [[ "${#skills[@]}" -eq 0 ]]; then
    echo "No plugin skills selected." >&2
    return 1
  fi

  for name in "${skills[@]}"; do
    if [[ -z "$name" || "$name" == .* || "$name" == */* ]]; then
      echo "Refusing suspicious skill name: $name" >&2
      return 2
    fi
    match=""
    for plugin in "$repo_root"/plugins/*; do
      directory="$plugin/skills/$name"
      [[ -f "$directory/SKILL.md" ]] || continue
      if [[ -L "$repo_root/plugins" || -L "$plugin" || -L "$plugin/skills" ||
            -L "$directory" || -L "$directory/SKILL.md" ]]; then
        echo "Refusing symlinked plugin skill: $directory" >&2
        return 1
      fi
      if [[ -n "$match" ]]; then
        echo "Ambiguous skill name: $name ($match and $directory)" >&2
        return 1
      fi
      match="$directory"
    done
    if [[ -z "$match" ]]; then
      echo "Unknown plugin skill: $name" >&2
      return 1
    fi
    plugin_skills+=("$match")
  done
}
