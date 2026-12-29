#!/usr/bin/env bash
# Reject fast model slugs and fast: true in a runtime.yaml.
set -euo pipefail
script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
file="${1:-}"
if [[ -z "$file" || ! -f "$file" ]]; then
  echo "usage: check-models.sh <runtime.yaml>" >&2
  exit 2
fi
if ! command -v python3 >/dev/null 2>&1; then
  echo "check-models.sh: python3 required for full validation" >&2
  exit 2
fi
if [[ ! -f "$script_dir/check_models.py" ]]; then
  echo "check-models.sh: missing check_models.py" >&2
  exit 2
fi
exec python3 "$script_dir/check_models.py" "$file"