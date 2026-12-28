#!/usr/bin/env bash
# Reject fast model slugs and fast: true in a runtime.yaml.
set -euo pipefail
script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
file="${1:-}"
if [[ -z "$file" || ! -f "$file" ]]; then
  echo "usage: check-models.sh <runtime.yaml>" >&2
  exit 2
fi
if command -v python3 >/dev/null 2>&1 && [[ -f "$script_dir/check_models.py" ]]; then
  exec python3 "$script_dir/check_models.py" "$file"
fi
# Fallback without Python
if command -v yq >/dev/null 2>&1; then
  if yq -e '.. | select(tag == "!!map") | .fast // empty' "$file" 2>/dev/null | grep -qiE '^(true|yes|on|y)$'; then
    echo "fast: true is not allowed" >&2
    exit 1
  fi
fi
echo "check-models.sh: python3 required for full validation" >&2
exit 2