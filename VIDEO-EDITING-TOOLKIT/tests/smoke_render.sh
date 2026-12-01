#!/usr/bin/env bash
set -euo pipefail

TOOLKIT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
PYTHON_BIN=python3
TMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TMP_DIR"' EXIT
mkdir -p "$TMP_DIR/job" "$TMP_DIR/dist"

ffmpeg -hide_banner -loglevel error -y \
  -f lavfi -i "color=c=navy:s=720x1280:r=30:d=4" \
  -f lavfi -i "sine=frequency=440:duration=4" \
  -shortest -c:v libx264 -pix_fmt yuv420p -c:a aac "$TMP_DIR/job/source.mp4"

# Synthetic media only. This never handles private user footage.
cat > "$TMP_DIR/job/edit-plan-no-subtitles.json" <<'JSON'
{
  "version": 1,
  "fps": 30,
  "cuts": [{"start": 1.0, "end": 1.3}],
  "zoom_events": [{"start": 2.0, "end": 3.0, "zoom": 1.08}],
  "titles": [{"start": 0.3, "end": 1.8, "text": "Toolkit smoke test", "position": "top"}],
  "sfx": []
}
JSON
"$PYTHON_BIN" "$TOOLKIT_DIR/scripts/video_toolkit.py" approve \
  --source "$TMP_DIR/job/source.mp4" --no-subtitles \
  --approval "$TMP_DIR/job/approval-no-subtitles.json" --confirm-user-approval
"$PYTHON_BIN" "$TOOLKIT_DIR/scripts/video_toolkit.py" render \
  --input "$TMP_DIR/job/source.mp4" --plan "$TMP_DIR/job/edit-plan-no-subtitles.json" \
  --approval "$TMP_DIR/job/approval-no-subtitles.json" --output "$TMP_DIR/dist/final-no-subtitles.mp4"
"$PYTHON_BIN" "$TOOLKIT_DIR/scripts/video_toolkit.py" validate --input "$TMP_DIR/dist/final-no-subtitles.mp4"

# Captions and SFX integration using generated test media.
ffmpeg -hide_banner -loglevel error -y -f lavfi -i "sine=frequency=880:duration=0.25" "$TMP_DIR/job/test-sfx.wav"
cat > "$TMP_DIR/job/approved-subtitles.json" <<'JSON'
{
  "version": 1,
  "language": "en",
  "segments": [
    {"start": 0.4, "end": 1.8, "parts": [
      {"text": "This is ", "style": "normal"},
      {"text": "important", "style": "gold"},
      {"text": " text", "style": "script"}
    ]}
  ]
}
JSON
cat > "$TMP_DIR/job/edit-plan-captions.json" <<JSON
{
  "version": 1,
  "fps": 30,
  "cuts": [{"start": 2.7, "end": 3.0}],
  "zoom_events": [{"start": 3.1, "end": 3.7, "zoom": 1.08}],
  "titles": [],
  "sfx": [{"path": "$TMP_DIR/job/test-sfx.wav", "at": 2.0, "volume": 0.1}]
}
JSON
"$PYTHON_BIN" "$TOOLKIT_DIR/scripts/video_toolkit.py" approve \
  --source "$TMP_DIR/job/source.mp4" --subtitles "$TMP_DIR/job/approved-subtitles.json" \
  --approval "$TMP_DIR/job/approval-subtitles.json" --confirm-user-approval
"$PYTHON_BIN" "$TOOLKIT_DIR/scripts/video_toolkit.py" render \
  --input "$TMP_DIR/job/source.mp4" --plan "$TMP_DIR/job/edit-plan-captions.json" \
  --subtitles "$TMP_DIR/job/approved-subtitles.json" \
  --approval "$TMP_DIR/job/approval-subtitles.json" --output "$TMP_DIR/dist/final-with-captions.mp4"
"$PYTHON_BIN" "$TOOLKIT_DIR/scripts/video_toolkit.py" validate --input "$TMP_DIR/dist/final-with-captions.mp4"
