# Motion Effects Engine — Integration Specification

## Source and licence
Upstream: https://github.com/ravexcode/claude-reel-motion-effects-skill
License: MIT. Preserve the upstream LICENSE and copyright notice in copied/adapted code. Record upstream version, source commit, local patches and dependency licences in THIRD-PARTY-NOTICES. Do not vendor dependencies without licence review.

This is an implementation specification. It does not mean the engine or all effects are already installed or production-ready.

## The 17 scene templates

| ID | Name | Matte required | Typical use |
|---|---|---:|---|
| orbit | Orbit | Yes | 3D ring of screenshot cards around speaker |
| couch-wall | Couch Wall | Yes | Proof collage behind speaker |
| ui-world | UI World | No | App UI acts out a spoken workflow |
| frame-break | Frame Break | Yes | Speaker breaks out of a social post frame |
| digital-zoom | Digital Zoom | No | Word-triggered punch-ins and captions |
| phone-mockup | Phone Mockup | No | Floating 3D phone and app flow |
| checklist | Checklist | No | Step-by-step animated checklist |
| headline-wall | Headline Wall | Yes | Headlines and comments behind speaker |
| zoom-through-cut | Zoom-through Cut | No | Zoom blur through a genuine cut |
| chart-grow | Chart Grow | Yes | Animated line chart from verified metrics |
| pull-back-reveal | Pull-back Reveal | No | Shot pulls back into app/window |
| green-screen | Green Screen | Yes | Replace room with genuine product UI |
| paper-cut | Paper Cut | Yes | Scrapbook/person sticker and marker text |
| doodle-boil | Doodle Boil | Yes | Chalk outline and animated doodles |
| vertigo | Vertigo / Dolly Zoom | Yes | Stretch room around a fixed speaker |
| cover-story | Cover Story | Yes | Editorial magazine-cover intro |
| glass-type | Glass Type | Yes | Refractive 3D theme letters behind speaker |

## Chat commands

These are desired chat aliases; implement a dispatcher before claiming they execute.

- `/motion-effects check`
- `/motion-effects list`
- `/motion-effects preview <video> --effect <id> --at "<word or phrase>" [--duration 3]`
- `/motion-effects preview-all <video>`
- `/motion-effects compare <video> --effects <id,id,...> --at "<phrase>"`
- `/motion-effects auto <video>`
- `/motion-effects apply <video> --effect <id> --at "<word or phrase>"`
- `/motion-effects revise <scene-id> <instruction>`
- `/motion-effects remove <scene-id>`
- `/motion-effects export-contact-sheet <job-id>`

## Target CLI wrappers (implement and test)
- `python VIDEO-EDITING-TOOLKIT/scripts/motion_effects.py check`
- `python VIDEO-EDITING-TOOLKIT/scripts/motion_effects.py list`
- `python VIDEO-EDITING-TOOLKIT/scripts/motion_effects.py preview --input <private-video> --effect <id> --at "<phrase>" --duration 3`
- `python VIDEO-EDITING-TOOLKIT/scripts/motion_effects.py preview-all --input <private-video>`
- `python VIDEO-EDITING-TOOLKIT/scripts/motion_effects.py compare --input <private-video> --effects orbit,paper-cut,glass-type --at "<phrase>"`
- `python VIDEO-EDITING-TOOLKIT/scripts/motion_effects.py apply --input <private-video> --effect <id> --at "<phrase>"`

These wrappers are a required implementation target, not assumed to exist now.

## Pipeline
1. Securely receive the private video in the job workspace; never put source footage in Git.
2. Inspect metadata and transcribe at word-level timestamps in the actual spoken language.
3. Apply the mandatory subtitle approval/no-subtitles gate before any render, preview render or contact sheet.
4. Analyse footage and suggest trigger words/times plus one suitable effect per idea. Obtain effect-plan approval before render.
5. Generate a subject matte once if any selected effect requires it. Inspect edge quality, flicker, holes and silhouette. Matte-free effects must not depend on it.
6. Prepare one scene folder per effect, set params from upstream recipes, render with the upstream headless Chrome renderer, and make contact sheets.
7. QA each preview for timing, legibility, safe zones, face visibility, clipping and matte artefacts.
8. Assemble approved scenes over the original footage, preserve original audio and run full QC.
9. Deliver MP4 plus exact four-column Graphic Plan and separate Sound Design Plan to the same chat where supported. Do not claim delivery if the host cannot attach the file.

## Runtime
Upstream documents Python 3.9+, FFmpeg, Node 18+, Chrome/Chromium via Playwright, faster-whisper, and for matte scenes onnxruntime, numpy and opencv-python-headless. Install in an isolated, pinned environment and run upstream doctor checks. Model downloads and dependency compatibility must be verified.

## Timing / composition
- Trigger 2–3 frames (about 0.08 s at 30 fps) before a spoken word when appropriate.
- Fast entrance 0.2–0.35 s, readable hold, clean exit.
- One primary idea at a time; do not repeat the same heavy effect consecutively.
- Leave at least 1.5 s of plain talking between heavy effects unless the approved plan justifies otherwise.
- Conservative reserves: top 220 px, bottom 380 px, right 140 px; verify against the actual platform preview.
- Never let front-layer graphics cover the face. Behind-subject effects require a clean matte.
- Scene animation must be deterministic by time/frame; no wall-clock time, CSS transitions, CSS animations or setTimeout.

## Integration strategy
Keep FFmpeg Toolkit V1 intact. Integrate this as a separate optional scene-rendering backend. Do not silently claim V1 supports these effects. Prove one matte-free scene (checklist) and one matte scene (paper-cut) before porting all 17.

## Status per effect
Use SPECIFIED → TEMPLATE_IMPORTED → RENDERABLE → QC_PASSED → PRODUCTION_READY. Each status requires evidence. Copying documentation or importing a skill is not a successful render.

## Privacy and safety
Never send private user video through GitHub Actions. Keep extracted frames, matte files, scene folders, contact sheets and rendered clips in ignored private job/temp storage only.
