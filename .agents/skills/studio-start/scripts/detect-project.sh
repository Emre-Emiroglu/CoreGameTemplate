#!/usr/bin/env bash
# Prints observations about the repository for /studio-start (key: value lines). Never decides, never writes.
# Usage: bash .claude/skills/studio-start/scripts/detect-project.sh [repo-root]
set -uo pipefail
root="${1:-$(git rev-parse --show-toplevel 2>/dev/null || pwd)}"
cd "$root" || exit 1
echo "repo_root: $root"
echo "git_branch: $(git rev-parse --abbrev-ref HEAD 2>/dev/null || echo none)"
echo "git_uncommitted_files: $(git status --porcelain 2>/dev/null | wc -l | tr -d ' ')"

has_dep() { grep -q "\"$1" "$2" 2>/dev/null && echo yes || echo no; }

found=0
while IFS= read -r version_file; do
  found=1
  project="$(dirname "$(dirname "$version_file")")"
  rel="${project#./}"; [ "$rel" = "." ] && rel="(repo root)"
  manifest="$project/Packages/manifest.json"
  echo "unity_project: $rel"
  echo "  unity_version: $(sed -n 's/^m_EditorVersion: *//p' "$version_file")"
  echo "  dep_vcontainer: $(has_dep jp.hadashikick.vcontainer "$manifest")"
  echo "  dep_zenject: $( (grep -qiE '"com\.(svermeulen|mathijs-bakker)\.extenject|zenject' "$manifest" 2>/dev/null && echo yes) || echo no)"
  echo "  dep_signalbus: $(has_dep com.emreemiroglu.signalbus "$manifest")"
  echo "  dep_modelviewmediatorcontroller: $(has_dep com.emreemiroglu.modelviewmediatorcontroller "$manifest")"
  echo "  dep_unitask: $(has_dep com.cysharp.unitask "$manifest")"
  echo "  dep_urp: $(has_dep com.unity.render-pipelines.universal "$manifest")"
  echo "  dep_2d_packages: $( (grep -q '"com\.unity\.2d\.' "$manifest" 2>/dev/null && echo yes) || echo no)"
  echo "  dep_input_system: $(has_dep com.unity.inputsystem "$manifest")"
  echo "  dep_addressables: $(has_dep com.unity.addressables "$manifest")"
  echo "  dep_unity_ai_generators: $(has_dep com.unity.ai.generators "$manifest")"
  echo "  dep_gltfast: $(has_dep com.unity.cloud.gltfast "$manifest")"
  echo "  staging_folder: $( [ -d "$project/Assets/_Studio/Staging" ] && echo present || echo none)"
  echo "  emreemiroglu_packages: $(grep -o '"com\.emreemiroglu\.[a-z]*"' "$manifest" 2>/dev/null | tr -d '"' | sed 's/com\.emreemiroglu\.//' | tr '\n' ' ')"
  echo "  application_identifiers: $(sed -n '/applicationIdentifier:/,/^  [a-zA-Z]/p' "$project/ProjectSettings/ProjectSettings.asset" 2>/dev/null | grep -E '^    [A-Za-z]+:' | sed 's/^ *//' | tr '\n' ' ')"
  echo "  runtime_scripts: $(find "$project/Assets" -name '*.cs' -not -path '*/Plugins/*' -not -path '*/Editor/*' 2>/dev/null | wc -l | tr -d ' ')"
done < <(find . -maxdepth 4 -path '*/Library' -prune -o -path '*/node_modules' -prune -o -name ProjectVersion.txt -path '*/ProjectSettings/*' -print 2>/dev/null | sort)
[ "$found" -eq 0 ] && echo "unity_project: none found (searched 4 levels)"

echo "mcp_config: $( [ -f .mcp.json ] && echo .mcp.json || echo none)"
for provider in ludo meshy elevenlabs; do
  echo "mcp_$provider: $( (grep -qi "$provider" .mcp.json 2>/dev/null && echo configured) || echo not-found-in-.mcp.json)"
done

for tool in ludo meshy python3 ffmpeg npm; do
  echo "cli_$tool: $(command -v "$tool" >/dev/null 2>&1 && echo yes || echo no)"
done

profile="Studio/head-of-studio.md"
if [ -f "$profile" ]; then
  name="$(sed -n 's/^head_of_studio: *//p' "$profile" | tr -d '"')"
  echo "profile: $( [ -n "$name" ] && echo filled || echo empty)"
else
  echo "profile: missing"
fi
for folder in Design Technical Production Art Audio; do
  echo "studio_$folder: $(find "Studio/$folder" -name '*.md' ! -name README.md ! -name active.md 2>/dev/null | sort | tr '\n' ' ')"
done
echo "claude_md: $( [ -f CLAUDE.md ] && echo present || echo missing)"
