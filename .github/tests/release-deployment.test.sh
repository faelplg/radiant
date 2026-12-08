#!/usr/bin/env bash
# Run by hand: bash .github/tests/release-deployment.test.sh [workflow-copy]
set -euo pipefail

script_dir=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
workflow=${1:-"$script_dir/../workflows/release-deployment.yml"}

# Inspect the repository's block-style YAML without an additional dependency.
# Match only a direct job property, so a step-level guard cannot satisfy this.
guard=$(awk '
  /^jobs:$/ { jobs = 1; next }
  jobs && /^  release-deployment:$/ { job = 1; next }
  job && /^  [^ ]/ { exit }
  /^[^[:space:]#]/ { jobs = 0; job = 0 }
  job && /^    if:/ { print }
' "$workflow")
if [[ "$guard" != '    if: ${{ github.event.release.prerelease == false }}' ]]; then
  printf '%s\n' 'FAIL: release-deployment must have a job-level prerelease == false guard'
  exit 1
fi
printf '%s\n' 'PASS: job skips prereleases'

trigger=$(awk '
  /^on:$/ { block = 1; next }
  /^[^[:space:]#]/ { block = 0 }
  block && !/^[[:space:]]*(#|$)/ { sub(/^[[:space:]]+/, ""); print }
' "$workflow")
if [[ "$trigger" != $'release:\ntypes: [published]' ]]; then
  printf '%s\n' 'FAIL: trigger must be release published only'
  exit 1
fi
printf '%s\n' 'PASS: trigger is release published only'
