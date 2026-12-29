#!/usr/bin/env bash
set -eu
root="${1:-.}"
if ! python3 -B "$root/gates/test_release.py" "$root"; then
  echo "FAIL[error_path] A negative test failed" >&2
  echo "FIX[error_path] Check gates/test_release.py and restore rejection of invalid input" >&2
  exit 1
fi
