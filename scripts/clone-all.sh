#!/usr/bin/env bash
# Clone this collection with all 12 upstream submodules.
set -euo pipefail
URL="${1:-https://github.com/sasahussein01/claude-skills-collection.git}"
DIR="${2:-claude-skills-collection}"
git clone --recurse-submodules "$URL" "$DIR"
echo "Done: $DIR (master skill: $DIR/SKILL.md)"
