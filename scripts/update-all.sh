#!/usr/bin/env bash
# Update all upstream submodules to their latest remote HEAD.
# Review changes before committing the new pins. Vendored copies in skills/ are NOT auto-updated.
set -euo pipefail
cd "$(dirname "$0")/.."
git submodule sync --recursive
git submodule update --init --recursive --remote
git status --short
echo "Review the new submodule pins above, then commit if they look right."
