#!/usr/bin/env bash
# PreToolUse hook for Bash. Exit 2 blocks the command and sends stderr to Claude.
# This is a guard against accidents, not a security boundary.
set -uo pipefail

if ! command -v jq >/dev/null 2>&1; then
  echo "validate-bash: jq is not installed, command not checked" >&2
  exit 1
fi

cmd=$(jq -r '.tool_input.command // empty') || exit 1

# Start of a command: line start or after a separator, with optional sudo.
start='(^|[;&|(])[[:space:]]*(sudo[[:space:]]+)?'

block() {
  if grep -Eq -- "$1" <<<"$cmd"; then
    echo "Blocked by .claude/hooks/validate-bash.sh: $2" >&2
    exit 2
  fi
}

block "${start}rm[[:space:]]+(-[^[:space:]]+[[:space:]]+)*-([a-zA-Z]*[rR]|-recursive)[^;&|]*[[:space:]][\"']?(/|~|\\\$HOME|\\\$\{HOME\})/?\*?[\"']?([[:space:];&|)]|\$)" \
  "recursive delete of the root or home directory"
block "${start}git[[:space:]]+push[^;&|]*[[:space:]](--force|--force-with-lease(=[^[:space:]]*)?|-f)([[:space:]][^;&|]*)?[[:space:]]([^[:space:]]*:)?(main|master)([[:space:];&|)]|\$)" \
  "force push to main or master"
block "${start}git[[:space:]]+push[^;&|]*[[:space:]]([^[:space:]]*:)?(main|master)[[:space:]]([^;&|]*[[:space:]])?(--force|--force-with-lease|-f)([=[:space:];&|)]|\$)" \
  "force push to main or master"
block "${start}git[[:space:]]+push[^;&|]*[[:space:]]\+([^[:space:]]*:)?(main|master)([[:space:];&|)]|\$)" \
  "force push to main or master"
block "${start}(mkfs(\.[a-z0-9]+)?[[:space:]]|dd[[:space:]][^;&|]*of=/dev/(sd|nvme|vd|hd|disk))" \
  "write to a raw disk"
block "${start}(curl|wget)[[:space:]][^;&]*\|[[:space:]]*(sudo[[:space:]]+)?(ba|z|da)?sh([[:space:];&|)]|\$)" \
  "remote script piped to a shell; download and read it first"

exit 0
