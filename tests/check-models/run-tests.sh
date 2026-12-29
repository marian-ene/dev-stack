#!/usr/bin/env bash
set -euo pipefail
root="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
checker="$root/skills/setup-dev-stack/scripts/check-models.sh"
manifest="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/cases.tsv"
if [[ ! -x "$checker" ]]; then
  echo "missing checker: $checker" >&2
  exit 2
fi
fail=0
ran=0
while IFS=$'\t' read -r id expect path notes || [[ -n "${id:-}" ]]; do
  [[ -z "${id:-}" || "$id" =~ ^# ]] && continue
  ran=$((ran + 1))
  fixture="$(cd "$(dirname "$manifest")" && cd "$(dirname "$path")" && pwd)/$(basename "$path")"
  if [[ ! -f "$fixture" ]]; then
    echo "FAIL $id: missing $fixture" >&2
    fail=$((fail + 1))
    continue
  fi
  set +e
  "$checker" "$fixture" >/dev/null 2>&1
  got=$?
  set -e
  if [[ "$got" -ne "$expect" ]]; then
    echo "FAIL $id: expected exit $expect got $got ($notes)" >&2
    fail=$((fail + 1))
  else
    echo "ok  $id ($notes)"
  fi
done <"$manifest"
echo "---"
echo "ran $ran cases, failures $fail"
exit "$fail"