#!/usr/bin/env bash
# Dependency and environment checks for check-models (not fixture YAML).
set -euo pipefail
root="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
checker="$root/skills/setup-dev-stack/scripts/check-models.sh"
py_script="$root/skills/setup-dev-stack/scripts/check_models.py"
sample="$root/tests/check-models/fixtures/bad-fast-nested-role.yaml"
fail=0
ran=0

_assert_exit() {
  local id=$1 exp=$2
  shift 2
  ran=$((ran + 1))
  set +e
  local out
  out="$("$@" 2>&1)"
  got=$?
  set -e
  if [[ "$got" -ne "$exp" ]]; then
    echo "FAIL $id: expected exit $exp got $got" >&2
    echo "$out" >&2
    fail=$((fail + 1))
    return
  fi
  echo "ok  $id (exit $got)"
}

_assert_exit_msg() {
  local id=$1 exp=$2 needle=$3
  shift 3
  ran=$((ran + 1))
  set +e
  local out
  out="$("$@" 2>&1)"
  got=$?
  set -e
  if [[ "$got" -ne "$exp" ]] || [[ "$out" != *"$needle"* ]]; then
    echo "FAIL $id: expected exit $exp with message containing '$needle', got $got" >&2
    echo "$out" >&2
    fail=$((fail + 1))
    return
  fi
  echo "ok  $id (exit $got, message)"
}

if command -v python3 >/dev/null 2>&1; then
  # Mock missing python3 without stripping coreutils from PATH (CI runners need /usr/bin).
  _assert_exit_msg env-no-python3 2 "python3 required" \
    bash -c '
      command() {
        if [[ "$1" == "-v" && "$2" == python3 ]]; then return 1; fi
        builtin command "$@"
      }
      export -f command
      exec bash "$1" "$2"
    ' _ "$checker" "$sample"
  _assert_exit_msg env-no-pyyaml 2 "PyYAML required" \
    python3 -I -S "$py_script" "$sample"
  _assert_exit_msg env-no-pyyaml-nested 2 "PyYAML required" \
    python3 -I -S "$py_script" "$root/tests/check-models/fixtures/valid-breakfast-key.yaml"
else
  echo "skip python3 env tests (python3 not installed)" >&2
fi

echo "---"
echo "environment checks: ran $ran, failures $fail"
exit "$fail"