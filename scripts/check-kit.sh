#!/usr/bin/env bash
# Runs every check that the kit CI workflow runs. Usage: scripts/check-kit.sh
set -euo pipefail

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "${repo_root}"

install_hint="Install the pinned tools with: pip install -r scripts/requirements-check.txt"

for tool in python3 ruff shellcheck; do
  if ! command -v "${tool}" > /dev/null; then
    echo "Required tool not found: ${tool}. ${install_hint}" >&2
    exit 1
  fi
done

# Local results must match CI, so the linters must be the versions that CI installs.
pinned() { sed -n "s/^$1==//p" scripts/requirements-check.txt; }
ruff_pin="$(pinned ruff)"
shellcheck_pin="$(pinned shellcheck-py | cut -d. -f1-3)"
ruff_found="$(ruff --version | awk '{print $2}')"
shellcheck_found="$(shellcheck --version | awk '/^version:/ {print $2}')"
if [[ "${ruff_found}" != "${ruff_pin}" || "${shellcheck_found}" != "${shellcheck_pin}" ]]; then
  echo "Found ruff ${ruff_found} and shellcheck ${shellcheck_found}." >&2
  echo "CI uses ruff ${ruff_pin} and shellcheck ${shellcheck_pin}. ${install_hint}" >&2
  exit 1
fi

echo "==> Kit structure, references, links and eval fixtures"
python3 scripts/check_kit.py

echo "==> Python lint and format"
ruff check scripts
ruff format --check scripts

echo "==> Shell lint"
shellcheck scripts/*.sh .devcontainer/*.sh

echo "check-kit: all checks passed"
