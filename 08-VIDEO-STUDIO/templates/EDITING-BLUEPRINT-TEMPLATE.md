# Editing Blueprint — Template

> Internal production document. This is not a user-facing timeline UI and does not replace the four-column Graphic Plan.

## 1. Job and source

- Job ID:
- Source file:
- Source duration:
- Source dimensions / aspect ratio:
- Source frame rate:
- Audio streams:
- Output preset:
- User/project:
- Source inspection status:

## 2. Approved creative direction

- Primary editing archetype:
- Secondary archetype(s), if any:
- Approved style preset/version:
- Reference library used:
- Editing objective:
- Pacing intention:
- Speaker priority:
- User-specific constraints:

## 3. Subtitle approval state

- Transcript version:
- Subtitle version:
- Approval status: AWAITING_SUBTITLE_APPROVAL / SUBTITLES_APPROVED / NO_SUBTITLES_APPROVED
- Approved by:
- Approval timestamp:
- Exact approved version/hash:
- Notes on uncertain words:
- Subtitle layout preset:

**Hard gate:** no render, preview render, partial MP4 or final export unless the current video/edit version has SUBTITLES_APPROVED or NO_SUBTITLES_APPROVED.

## 4. Edit Plan — internal sequence

| # | Source in–out | Output in–out | Shot/framing | Cut/edit action | B-roll/asset | Reason / spoken cue |
|---|---|---|---|---|---|---|
| 1 |  |  |  |  |  |  |
| 2 |  |  |  |  |  |  |
| 3 |  |  |  |  |  |  |

Include source-relative and output-relative times where edits change timing. Mark estimates as approximate. This internal Edit Plan may contain additional technical detail; it does not replace the user-facing Graphic Plan.

## 5. Graphic Plan — mandatory user-facing table

Use exactly these four columns. Do not add sound as a fifth column.

| # | Час | Субтитри (золотим = виділено голосом, курсивом = Great Vibes) | Камера / ефект |
|---|---|---|---|
| 1 | 0:00–0:04.0 | [Повний погоджений текст] | [Кадр, композиція, ефекти, тексти на екрані з підтаймкодами] |
| 2 | 0:04.0–0:08.0 | [Повний погоджений текст] | [Кадр, композиція, ефекти, тексти на екрані з підтаймкодами] |

Rows must cover the full output duration, with no unexplained gaps or overlaps. All visible text and visual events must be mapped. Bold = gold vocal emphasis; italic = Great Vibes.

## 6. Text and safe-zone map

| Element | Time in–out | Text/style | Position / bounds | Safe-zone check | Collision check |
|---|---|---|---|---|---|
| Hook |  |  |  |  |  |
| Main subtitles |  |  |  |  |  |
| Emphasis word |  |  |  |  |  |
| Floating card |  |  |  |  |  |
| CTA |  |  |  |  |  |

Safe-zone status:
- Top/interface reserve checked:
- Bottom/caption reserve checked:
- Left/right reserve checked:
- Speaker face/hands unobstructed:
- Profile/platform preview checked where available:
- Unverified constraints:

## 7. Sound Design Plan — separate from Graphic Plan

| # | Time | Visual trigger | Sound / asset | Mix note |
|---|---|---|---|---|
| 1 |  |  |  |  |
| 2 |  |  |  |  |

- Existing source audio: preserve / clean / balance / other:
- New background music: not allowed unless explicitly requested and approved.
- Voice priority checked:
- SFX provenance/licence checked:
- SFX clipping/masking check:
- If no added SFX: record “No additional SFX”.

## 8. Motion-graphics event specs

| Element ID | Asset/source | Position & size | Entrance | Hold | State/movement | Exit | Layer order |
|---|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |  |

## 9. Visual rhythm check

- Planned noticeable visual changes approximately every 3–4 seconds:
- Variety of changes (crop/zoom, B-roll, graphic, composition, cut):
- Repeated effects avoided:
- Longer static holds with creative rationale:
- Changes synchronised to speech/emphasis/pauses:

## 10. QC and delivery

- Subtitle version matches approved version:
- Graphic Plan matches rendered MP4:
- Sound Design Plan matches final audio:
- Safe zones and text collisions checked:
- Voice intelligibility and clipping checked:
- No unrequested background music:
- Frame size/aspect ratio/fps checked:
- Black frames / freeze frames checked:
- Audio-video sync checked:
- MP4 opens and plays:
- Chat attachment delivery confirmed:
- Temporary-file cleanup status:
- QC status: PASS / FAIL / NOT RUN
- Limitations / checks not performed:
