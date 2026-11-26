#!/usr/bin/env bash
# PostToolUse hook: run ansible-lint on YAML files the agent just edited.
# Always exits 0 (never blocks the agent); prints a short report to stdout.
# The raw payload of the last call is saved so the parsing can be adjusted.
set -u

LOG_DIR="${HOME}/.copilot/hooks/logs"
mkdir -p "$LOG_DIR"
payload="$(cat)"
printf '%s\n' "$payload" > "$LOG_DIR/last-payload.json"

files="$(printf '%s' "$payload" | python3 -c '
import json, sys
try:
    data = json.load(sys.stdin)
except Exception:
    sys.exit(0)
found = []
def walk(o):
    if isinstance(o, dict):
        for v in o.values():
            walk(v)
    elif isinstance(o, list):
        for v in o:
            walk(v)
    elif isinstance(o, str) and o.lower().endswith((".yml", ".yaml")):
        found.append(o)
walk(data.get("tool_input", data) if isinstance(data, dict) else data)
print("\n".join(dict.fromkeys(found)))
' 2>/dev/null)"

[ -z "$files" ] && exit 0

if ! command -v ansible-lint >/dev/null 2>&1; then
  echo "[ansible-lint hook] ansible-lint not found in PATH; skipped."
  exit 0
fi

while IFS= read -r f; do
  [ -f "$f" ] || continue
  dir="$(dirname "$f")"
  root="$(git -C "$dir" rev-parse --show-toplevel 2>/dev/null)" || continue
  rel="${f#"$root"/}"
  case "$rel" in specs/*|.github/*|docs/*) continue ;; esac
  out="$(cd "$root" && ansible-lint --nocolor "$rel" 2>&1)"
  rc=$?
  if [ $rc -eq 0 ]; then
    echo "[ansible-lint hook] OK: $rel"
  else
    echo "[ansible-lint hook] FINDINGS in $rel:"
    printf '%s\n' "$out" | head -n 40
  fi
done <<< "$files"

exit 0
