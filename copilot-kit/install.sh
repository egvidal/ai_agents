#!/usr/bin/env bash
# Installs the kit into ~/.copilot. Existing items with the same name are
# backed up (suffix .bak-<timestamp>) before being replaced.
set -eu
KIT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DEST="${HOME}/.copilot"
TS="$(date +%Y%m%d-%H%M%S)"

install_dir() {  # <source dir> <destination dir>
  if [ -e "$2" ]; then mv "$2" "$2.bak-$TS"; echo "backup: $2.bak-$TS"; fi
  mkdir -p "$(dirname "$2")"
  cp -r "$1" "$2"
  echo "installed: $2"
}

mkdir -p "$DEST/skills" "$DEST/hooks/scripts"

for s in "$KIT_DIR"/skills/*/; do
  install_dir "${s%/}" "$DEST/skills/$(basename "$s")"
done

cp "$KIT_DIR/hooks/scripts/ansible-lint-changed.sh" "$DEST/hooks/scripts/ansible-lint-changed.sh"
chmod +x "$DEST/hooks/scripts/ansible-lint-changed.sh"

# The hook config needs an absolute path, so it is generated here.
if [ -e "$DEST/hooks/lint.json" ]; then mv "$DEST/hooks/lint.json" "$DEST/hooks/lint.json.bak-$TS"; fi
cat > "$DEST/hooks/lint.json" << JSON
{
  "hooks": {
    "PostToolUse": [
      {
        "type": "command",
        "command": "bash $DEST/hooks/scripts/ansible-lint-changed.sh",
        "timeout": 60
      }
    ]
  }
}
JSON
echo "installed: $DEST/hooks/lint.json"
echo "Done. Reload VS Code and check Chat: Open Customizations."
