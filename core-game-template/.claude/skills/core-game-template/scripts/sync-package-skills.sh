#!/usr/bin/env bash
# Copies the agent skills shipped by the com.emreemiroglu.* packages (Skills~/<skill>) into
# .claude/skills (and .agents/skills if it exists) so agents load them automatically.
# Run from the Unity project folder (core-game-template/) after Unity has resolved the packages.
# Usage: bash .claude/skills/core-game-template/scripts/sync-package-skills.sh [project-dir]
set -euo pipefail

project="${1:-.}"
cache="$project/Library/PackageCache"
embedded="$project/Packages"

if [ ! -d "$cache" ] && [ ! -d "$embedded" ]; then
  echo "No Library/PackageCache or Packages folder under '$project'. Open the project in Unity once first." >&2
  exit 1
fi

targets=("$project/.claude/skills")
[ -d "$project/.agents/skills" ] && targets+=("$project/.agents/skills")

count=0
shopt -s nullglob
for skill in "$cache"/com.emreemiroglu.*/Skills~/*/ "$embedded"/com.emreemiroglu.*/Skills~/*/; do
  [ -f "$skill/SKILL.md" ] || continue
  name="$(basename "$skill")"
  for target in "${targets[@]}"; do
    mkdir -p "$target"
    rm -rf "${target:?}/$name"
    cp -R "$skill" "$target/$name"
  done
  echo "synced $name"
  count=$((count + 1))
done

echo "$count package skill(s) synced into: ${targets[*]}"
