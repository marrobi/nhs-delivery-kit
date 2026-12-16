#!/usr/bin/env bash
# Runs every check that the kit CI workflow runs. Usage: scripts/check-kit.sh
set -euo pipefail

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "${repo_root}"

for tool in python3 ruff shellcheck; do
  if ! command -v "${tool}" > /dev/null; then
    echo "Required tool not found: ${tool}." >&2
    echo "Install ruff and PyYAML with: pip install -r scripts/requirements-check.txt" >&2
    echo "Install shellcheck with your package manager, for example: sudo apt-get install shellcheck" >&2
    exit 1
  fi
done

echo "==> Kit structure, references, links and eval fixtures"
python3 scripts/check_kit.py

echo "==> Python lint and format"
ruff check scripts
ruff format --check scripts

echo "==> Shell lint"
shellcheck scripts/*.sh .devcontainer/*.sh

echo "check-kit: all checks passed"
