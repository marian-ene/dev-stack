#!/usr/bin/env bash
# Reject fast model slugs and fast: true in a runtime.yaml.
set -euo pipefail
file="${1:-}"
if [[ -z "$file" || ! -f "$file" ]]; then
  echo "usage: check-models.sh <runtime.yaml>" >&2
  exit 2
fi
if grep -Eiq '^[[:space:]]*(-[[:space:]]*)?(\{[^}]*[[:space:]])?model:[[:space:]]*[^#[:space:]]*fast' "$file"; then
  echo "model slug contains fast" >&2
  exit 1
fi
if grep -Eiq 'fast:[[:space:]]*(true|"true"|'\''true'\'')' "$file"; then
  echo "fast: true is not allowed" >&2
  exit 1
fi
exit 0
