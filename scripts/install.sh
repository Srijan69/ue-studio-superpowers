#!/usr/bin/env bash
# Installs the UE Studio Superpowers skills for Codex, Claude Code, or another agent.
# Usage: bash scripts/install.sh [target-skills-dir]
set -euo pipefail

SRC="$(cd "$(dirname "$0")/.." && pwd)/skills"
TARGET="${1:-${CODEX_HOME:-$HOME/.codex}/skills}"

if [[ ! -d "$SRC" ]]; then
  echo "Error: skills directory not found at $SRC" >&2
  exit 1
fi

mkdir -p "$TARGET"
count=0
for dir in "$SRC"/*/; do
  [[ -d "$dir" ]] || continue
  clean_dir="${dir%/}"
  name="$(basename "$clean_dir")"
  rm -rf "$TARGET/$name"
  cp -R "$clean_dir" "$TARGET/$name"
  count=$((count + 1))
done

echo "Installed $count skills into: $TARGET"
echo "Restart your agent, then copy templates/AGENTS.md (or templates/CLAUDE.md) into your Unreal project."
