#!/usr/bin/env bash
# Synthetic end-to-end check of the Smart Cut workflow. Generated tones stand in
# for speech; no private footage is ever used here.
set -euo pipefail

TOOLKIT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
PY=python3
VT="$TOOLKIT_DIR/scripts/video_toolkit.py"
TMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TMP_DIR"' EXIT
J="$TMP_DIR/job"
mkdir -p "$J" "$TMP_DIR/dist"

# "Speech" = 300 Hz tone during these intervals, low noise elsewhere (room tone).
SPEECH="between(t,0.5,1.95)+between(t,2.3,2.85)+between(t,4.0,6.35)+between(t,8.0,9.15)"
ffmpeg -hide_banner -loglevel error -y \
  -f lavfi -i "color=c=darkgreen:s=720x1280:r=30:d=10" \
  -f lavfi -i "aevalsrc='0.5*sin(2*PI*300*t)*gt(${SPEECH},0)+0.002*(random(0)-0.5)':s=48000:d=10" \
  -shortest -c:v libx264 -pix_fmt yuv420p -c:a aac "$J/source.mp4"

"$PY" - "$J/transcript.json" <<'PY'
import json, sys
def seq(text, start, step=0.3):
    words, t = [], start
    for w in text.split():
        words.append({"start": round(t, 3), "end": round(t + step - 0.05, 3), "text": w, "probability": 0.95}); t += step
    return {"start": words[0]["start"], "end": words[-1]["end"], "text": text, "words": words}
segments = [seq("So today I want to", 0.5), seq("wait, no.", 2.3),
            seq("So today I want to talk about vocabulary.", 4.0), seq("It matters a lot.", 8.0)]
json.dump({"segments": segments, "language": "en"}, open(sys.argv[1], "w"))
PY

"$PY" "$VT" smart-cut --input "$J/source.mp4" --transcript "$J/transcript.json" \
  --output "$J/smart-cut.json" --report "$J/smart-cut-report.md" --noise-db auto
grep -q "Take Comparison Report" "$J/smart-cut-report.md"

"$PY" "$VT" continuity-check --input "$J/source.mp4" --decisions "$J/smart-cut.json" \
  --frames-dir "$J/continuity" --output "$J/continuity.json"
ls "$J/continuity"/*.jpg >/dev/null

# Without explicit user approval, apply must refuse.
if "$PY" "$VT" apply-cuts --input "$J/source.mp4" --decisions "$J/smart-cut.json" --plan-out "$J/edit-plan.json" 2>/dev/null; then
  echo "apply-cuts ran without --confirm-user-approval" >&2; exit 1
fi

"$PY" "$VT" apply-cuts --input "$J/source.mp4" --decisions "$J/smart-cut.json" \
  --plan-out "$J/edit-plan.json" --kept-transcript "$J/kept-transcript.json" \
  --report "$J/smart-cut-final.md" --confirm-user-approval
"$PY" - "$J/kept-transcript.json" <<'PY'
import json, sys
texts = [p["text"] for p in json.load(open(sys.argv[1]))["phrases"]]
assert texts == ["So today I want to talk about vocabulary.", "It matters a lot."], texts
PY

"$PY" "$VT" approve --source "$J/source.mp4" --no-subtitles --approval "$J/approval.json" --confirm-user-approval
"$PY" "$VT" render --input "$J/source.mp4" --plan "$J/edit-plan.json" --approval "$J/approval.json" \
  --output "$TMP_DIR/dist/final.mp4"
"$PY" "$VT" validate --input "$TMP_DIR/dist/final.mp4" >/dev/null

"$PY" - "$TMP_DIR/dist/final.mp4" "$J/edit-plan.json" <<'PY'
import json, subprocess, sys
dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                     "-of", "default=nw=1:nk=1", sys.argv[1]]).decode())
plan = json.load(open(sys.argv[2]))
expected = 10.0 - sum(c["end"] - c["start"] for c in plan["cuts"])
assert abs(dur - expected) < 0.15, (dur, expected)
print(f"Smart Cut render duration OK: {dur:.2f}s (expected {expected:.2f}s)")
PY

# Editing the decisions after approval must re-lock rendering.
"$PY" - "$J/smart-cut.json" <<'PY'
import json, sys
d = json.load(open(sys.argv[1])); d["overrides"]["tampered"] = "KEEP"; json.dump(d, open(sys.argv[1], "w"))
PY
if "$PY" "$VT" render --input "$J/source.mp4" --plan "$J/edit-plan.json" --approval "$J/approval.json" \
     --output "$TMP_DIR/dist/again.mp4" 2>/dev/null; then
  echo "render ignored changed Smart Cut decisions" >&2; exit 1
fi
echo "Smart Cut smoke test passed"
