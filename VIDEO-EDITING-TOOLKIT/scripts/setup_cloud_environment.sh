#!/usr/bin/env bash
set -euo pipefail

# Run only inside a supported Claude Code cloud session; never on the user's Mac.
TOOLKIT_DIR="$(cd "$(dirname "$0")/.." && pwd)"

if ! command -v ffmpeg >/dev/null 2>&1 || ! command -v ffprobe >/dev/null 2>&1; then
  if command -v apt-get >/dev/null 2>&1; then
    if command -v sudo >/dev/null 2>&1; then SUDO=sudo; else SUDO=""; fi
    $SUDO apt-get update
    $SUDO apt-get install -y --no-install-recommends ffmpeg fontconfig fonts-dejavu-core curl ca-certificates python3-venv
  else
    echo "This setup script currently supports Debian/Ubuntu cloud environments (apt-get)." >&2
    exit 1
  fi
fi

python3 -m venv "$TOOLKIT_DIR/.venv"
"$TOOLKIT_DIR/.venv/bin/python" -m pip install --upgrade pip
"$TOOLKIT_DIR/.venv/bin/python" -m pip install -r "$TOOLKIT_DIR/requirements.txt"
"$TOOLKIT_DIR/.venv/bin/python" -m pip install -r "$TOOLKIT_DIR/requirements-transcription.txt"

FONT_DIR="$HOME/.local/share/fonts"
mkdir -p "$FONT_DIR"
curl -fsSL "https://raw.githubusercontent.com/google/fonts/main/ofl/greatvibes/GreatVibes-Regular.ttf" -o "$FONT_DIR/GreatVibes-Regular.ttf"
fc-cache -f "$FONT_DIR" || true

ffmpeg -version | head -n 1
ffprobe -version | head -n 1
"$TOOLKIT_DIR/.venv/bin/python" "$TOOLKIT_DIR/scripts/video_toolkit.py" --help >/dev/null
printf '\nVideo Editing Toolkit V1 environment is ready.\n'
printf 'Run commands with: %s/.venv/bin/python %s/scripts/video_toolkit.py\n' "$TOOLKIT_DIR" "$TOOLKIT_DIR"
