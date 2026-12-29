#!/usr/bin/env bash
# Usage: bash scripts/install.sh [--force] [target-skills-dir]
set -euo pipefail

force=false
if [[ ${1:-} == --force ]]; then
  force=true
  shift
fi
if [[ $# -gt 1 || ${1:-} == -* ]]; then
  echo "Usage: bash scripts/install.sh [--force] [target-skills-dir]" >&2
  exit 2
fi

src="$(cd "$(dirname "$0")/../skills" && pwd -P)"
target="${1:-${CODEX_HOME:-$HOME/.codex}/skills}"
mkdir -p -- "$target"
target="$(cd -- "$target" && pwd -P)"
if [[ "$target" -ef "$src" || "$target/" == "$src/"* || "$src/" == "$target/"* || "$target" == / ]]; then
  echo "Choose a target outside the source tree and its parents." >&2
  exit 1
fi

# Check every destination before copying anything.
conflict=false
for dir in "$src"/*; do
  [[ -d "$dir" ]] || continue
  dest="$target/${dir##*/}"
  if [[ -L "$dest" || ( -e "$dest" && ! -d "$dest" ) ]]; then
    echo "Refusing to replace a link or file: $dest" >&2
    exit 1
  fi
  if [[ -d "$dest" ]]; then
    echo "Warning: replacement would remove local changes in $dest" >&2
    conflict=true
  fi
done
if [[ "$conflict" == true && "$force" != true ]]; then
  echo "No skills changed. Back up local changes and rerun with --force to replace these folders." >&2
  exit 1
fi

count=0
for dir in "$src"/*; do
  [[ -d "$dir" ]] || continue
  dest="$target/${dir##*/}"
  if [[ "$force" == true && -d "$dest" ]]; then
    rm -rf -- "$dest"
  fi
  cp -R "$dir" "$dest"
  count=$((count + 1))
done

echo "Installed $count skills into: $target"
echo "Restart your agent, then copy templates/AGENTS.md (or templates/CLAUDE.md) into your Unreal project."
