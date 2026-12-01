#!/usr/bin/env bash
set -euo pipefail

OUTPUT="${1:-dist/course-ai-system-shareable.zip}"
ROOT="$(git rev-parse --show-toplevel)"
cd "$ROOT"

if ! git rev-parse --verify HEAD >/dev/null 2>&1; then
  echo "No committed HEAD exists. Commit the reviewed toolkit changes first." >&2
  exit 1
fi

mkdir -p "$(dirname "$OUTPUT")"
git archive --format=zip --prefix=course-ai-system/ HEAD -o "$OUTPUT"

python3 - "$OUTPUT" <<'PY'
import sys
import zipfile

archive = sys.argv[1]
forbidden_fragments = (
    ".user-profile/",
    "COURSE_AI_ASSETS_01-03/",
    "COURSE_AI_ASSETS_01-03.zip",
    ".env",
    "secrets/",
    "credentials/",
)

with zipfile.ZipFile(archive) as zf:
    names = zf.namelist()
    forbidden = [name for name in names if any(fragment in name for fragment in forbidden_fragments)]
    if forbidden:
        print("Export rejected: private/source files were found:", file=sys.stderr)
        for item in forbidden:
            print(f" - {item}", file=sys.stderr)
        sys.exit(1)
    if "course-ai-system/CLAUDE.md" not in names:
        raise SystemExit("Export rejected: CLAUDE.md missing")
    if "course-ai-system/.claude/skills/onboarding/SKILL.md" not in names:
        raise SystemExit("Export rejected: onboarding Skill missing")

print(f"Verified shareable export: {archive}")
print(f"Files in archive: {len(names)}")
PY

echo "Shareable toolkit ZIP created: $OUTPUT"
echo "The archive contains blank templates and shared tools only; each recipient must complete /onboarding."
