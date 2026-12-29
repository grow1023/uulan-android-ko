#!/usr/bin/env bash
set -eu
root="${1:-.}"
if ! python3 -B "$root/gates/check_release.py" "$root"; then
  echo "FAIL[release] Release checks failed" >&2
  echo "FIX[release] Compare the reported file with the reviewed release and rerun make verify" >&2
  exit 1
fi
