# REEL AI STUDIO — CLAUDE CHAT-BASED VIDEO EDITING AGENT
## Canonical Build Master Prompt v11

**Product direction:** chat-first AI video editing agent
**Input:** user-authorised Google Drive folder
**Output:** finished MP4 attachment returned to the same chat
**Out of scope:** standalone editor, timeline UI, preview dashboard and final-video storage in Google Drive

## Role
Build the system inside this GitHub repository. Inspect before editing and preserve reusable specifications. Claude is the conversational director; an asynchronous cloud backend performs analysis, editing and rendering. Claude itself is not the renderer.

## Approved user experience
1. The user authorises one Google Drive folder as the source folder.
2. A watcher detects a new video.
3. The user receives a request in the same chat asking whether to start editing.
4. The user confirms or declines. This is approval to start the editing job; it is **not** approval of the subtitle text.
5. The backend downloads the source to protected temporary storage and analyses speech, visuals and audio.
6. The system transcribes the speech and prepares a complete, time-coded subtitle draft in the speaker's original language.
7. The system sends the full transcript and proposed subtitle segments to the user in the same chat. The job pauses while the user checks, corrects and explicitly approves the exact subtitle version, or explicitly chooses to proceed without subtitles.
8. **No render, preview render, partial MP4 or final export may begin before this subtitle decision is recorded.**
9. After subtitle approval, AI finalises the Edit Plan and a separate, time-coded Graphic Plan showing when each visual element appears and disappears.
10. The rendering engine edits the video using the approved subtitle version and validated plans.
11. The backend performs quality checks on the final video, approved subtitles and Graphic Plan.
12. The finished MP4 and the Graphic Plan are returned in the same chat. The user can request changes in natural language; if a change affects approved subtitle text or segmentation, the subtitle approval gate is repeated before the new render.

The user does not need a separate editor, preview panel, timeline or manual export workflow.

## Non-negotiable storage and delivery rule
Google Drive is an input source only. Never create an output folder there. Never upload completed Reels to Drive. Deliver the finished MP4 as an attachment in the chat, not only as a Drive link.

Use protected temporary backend storage for the input copy, intermediate assets and rendered video. After the host confirms successful chat delivery, clean up temporary files according to the agreed retention policy. If delivery fails, keep the job for a bounded TTL and offer a retry; do not use Drive as a fallback output destination.

GitHub may store code, documentation, schemas and neutral preset examples. It must not store private raw videos, output Reels, credentials or user-specific private content.

## Critical host proof of concept — do this first
A Drive watcher can detect a change and create a pending job. This does not prove that Claude can inject a message into an existing chat.

Before full build:
1. Deploy a minimal remote MCP/custom connector or equivalent supported integration.
2. Call a harmless health tool from the target Claude chat.
3. Authorise a private test Drive folder and detect a newly added small video.
4. Prove that the event can trigger an approval question in the same chat without the user first asking for a status.
5. Prove that the completed MP4 can be returned as an actual chat attachment, not merely a URL.
6. Request a natural-language revision and return a second version.
7. Confirm cleanup after successful delivery.
8. Document real host limits, video size/duration, latency, costs and required credentials.

If proactive message injection is unsupported, report a blocker. Do not pretend a pending job is a chat notification. Do not silently substitute Telegram, email or a separate web app. Request approval before changing the product requirement.

If MP4 attachment delivery is unsupported, document the actual alternatives and ask for approval; a URL is not equivalent to the requested attachment.

## Drive ingestion
Support a user-authorised folder, not merely an assumed public link. Implement scoped OAuth or a supported secure connector, folder selection, permissions, push notifications/webhooks where available, reliable polling fallback, channel renewal, deduplication, file validation, size/duration limits, incomplete-upload detection and safe retry.

When a new video is detected, create PENDING_APPROVAL. Do not download/process/render until the user confirms unless a separate pre-processing policy is explicitly approved. Never ask the user to make private videos public. Never ask for raw passwords or store OAuth tokens in GitHub.

## Chat tools and job state
Implement tool capabilities following repository naming conventions: retrieve pending videos; approve/reject a pending video; retrieve durable job status; retrieve the current transcript/subtitle draft; save user corrections; approve the exact subtitle version; explicitly approve a no-subtitles decision; request a revision; retrieve approved style presets; propose/approve a preset update; deliver a completed MP4 and its Graphic Plan in the same chat.

Use durable asynchronous states: DETECTED, PENDING_APPROVAL, REJECTED, DOWNLOADING, VALIDATING, ANALYSING, TRANSCRIBING, PREPARING_SUBTITLE_DRAFT, AWAITING_SUBTITLE_APPROVAL, SUBTITLES_APPROVED, NO_SUBTITLES_APPROVED, BUILDING_EDIT_PLAN, BUILDING_GRAPHIC_PLAN, GENERATING_ASSETS, RENDERING, QUALITY_CHECK, READY_FOR_DELIVERY, DELIVERING, COMPLETED, FAILED, EXPIRED. The backend must make RENDERING unreachable until the current job has SUBTITLES_APPROVED or NO_SUBTITLES_APPROVED for the current video/edit version.

The job record must include source file ID/metadata, user/project ownership, initial job-approval timestamp, transcript and subtitle-draft versions, exact approved subtitle version or explicit no-subtitles decision, subtitle approval timestamp/actor, style profile reference, edit-plan, graphic-plan and render versions, stage/progress, temporary storage references, QC and delivery results, cleanup status, retries and safe error details. Jobs must be idempotent.

## Video analysis and editing intelligence
Analyse file metadata, resolution, frame rate, duration and orientation; identify spoken language; transcribe speech and word timestamps where supported; detect pauses, fillers, repeated words and candidate cuts; analyse meaning, emphasis, contrast and story; inspect framing, gestures and composition; assess audio quality and existing music.

The interface language is Ukrainian by default, but the speaker's language must be detected rather than assumed. Do not translate subtitles automatically. Preserve meaning and flag uncertain transcription rather than inventing words.

Keep the speaker central. Analyse the source and prepare the transcript first. Do not treat an internal edit plan or graphic plan as permission to render. Finalise the Edit Plan and Graphic Plan after the user has approved the subtitle version or explicitly chosen no subtitles. The Edit Plan is backend implementation data, not a user-facing timeline. The Graphic Plan is a separate, user-readable time-coded production sheet delivered in chat with the MP4. Use approved styles by default; ask only when the request is materially ambiguous or would establish a new global style.

## Mandatory subtitle review and approval gate — blocking pre-render stage

Subtitle approval is a mandatory user decision for every video job that includes subtitles. It is separate from the initial approval to start editing.

### 1. Prepare the transcript and subtitle draft
- Detect the actual spoken language; do not assume it matches the interface language.
- Transcribe faithfully. Correct only obvious, high-confidence speech-recognition errors where the audio clearly supports the correction.
- Do not rewrite, paraphrase, translate, polish grammar, replace the speaker's wording or invent missing words. Preserve the speaker's actual language and meaning.
- Mark uncertain words visibly in square brackets, for example [unclear] or [слово?]. Never silently guess or fill gaps with invented wording.
- Prepare the complete proposed subtitle text with source-relative timecodes, punctuation and exact caption line breaks/segments. The user must be able to review the full text, not just a sample or summary. For a long video, split the review into manageable consecutive parts without omitting content.
- Keep the transcript and subtitle draft versioned. The exact wording, punctuation and segment breaks displayed to the user are the version awaiting approval.

### 2. Show it in chat and wait
Send a clear message in the same chat, for example:

> Перед субтитрами перевір, будь ласка, текст. Автоматичне розпізнавання може помилятися, тому я не буду вигадувати слова. Очевидні помилки виправила, а сумнівні місця позначила [у квадратних дужках].

Then display the full transcript/subtitle draft with timecodes. Invite the user to correct words, punctuation, caption line breaks or segments, or to explicitly say that subtitles should not be added.

After showing the draft, enter `AWAITING_SUBTITLE_APPROVAL` and stop. Do not start rendering in the background while waiting.

### 3. Require explicit approval
- Accept only a clear approval of the currently displayed version (for example, “Погоджую субтитри”, “Так, усе правильно, додавай”). Silence, an ambiguous reaction, or the initial “start editing” confirmation is not subtitle approval.
- If the user makes corrections, apply them exactly, show the revised affected content (and the complete revised version when needed to avoid ambiguity), increment the subtitle version and ask for approval again.
- If the user explicitly says not to add subtitles, record `NO_SUBTITLES_APPROVED`. Do not infer this choice from silence or unrelated instructions.
- Store approval against the exact subtitle version. Any later change to approved words, punctuation, translation, line breaks, segment boundaries or subtitle inclusion invalidates that approval and returns the job to `AWAITING_SUBTITLE_APPROVAL`.
- If approved cuts only shift timing without changing, removing or reordering spoken content or caption segments, timestamps may be recalculated while preserving the approved wording and segmentation. If content/segment structure changes, show the affected text again and obtain approval.

### 4. Hard render lock
**Do not render, preview-render, create a partial MP4 or begin final export until the current job has `SUBTITLES_APPROVED` or `NO_SUBTITLES_APPROVED`.** Enforce this in backend job-state validation, not only in conversational wording. The initial job approval cannot bypass this lock. If the approval state is missing, stale or tied to an older version, remain paused and ask the user.

### 5. Revisions after approval or delivery
If a requested revision changes spoken content, subtitle wording, punctuation, line breaks, segment boundaries or subtitle inclusion, prepare a new draft and repeat this gate before re-rendering. If the revision affects only unrelated graphics, colour or other visual details and the approved subtitle version remains unchanged, keep the existing approval.

A no-subtitles decision applies to that job only. Do not turn it into a global preference unless the user asks.

## Mandatory Graphic Plan — exact on-screen timing

Create a **Graphic Plan / План графіки** for every video-editing job. It must show what appears on screen, when it appears and when it disappears — from the opening hook to the final frame. This is a required user-facing companion deliverable to the edited video.

The Graphic Plan is generated before rendering so its timings can be used as part of the production plan. Return it in the same chat as the finished MP4. Show it earlier as well when the user asks to review it before render. It is a readable production sheet, not a timeline editor, preview panel or separate editing interface.

### Required columns

Use video-relative timecodes:
- Short videos: `MM:SS.mmm`, e.g. `00:03.200–00:06.500`.
- Longer videos: `HH:MM:SS.mmm`.
- Use frame numbers only when the frame rate is known and frame-level precision matters.
- Use measured word-level timestamps and frame analysis when available. Never invent millisecond/frame accuracy; mark estimates with `~` or `approximate`.

Each row must contain:
1. **Start–end timecode:** exact or explicitly approximate appearance and disappearance.
2. **Trigger / sync point:** the spoken word/phrase, scene change, gesture, action or music beat that cues it.
3. **Element and exact on-screen content:** e.g. hook/title, keyword emphasis, lower third, label, statistic, icon, arrow, diagram, screenshot, B-roll insert, decorative accent or CTA.
4. **Position and layer:** placement, relative size and relation to speaker, subtitles and other overlays.
5. **Motion:** entrance, hold/movement and exit; say `static` when there is no animation.
6. **Asset:** existing source file, required generated asset or `text-only`.
7. **Notes:** safe-zone, contrast, collision, readability and audio-sync considerations where relevant.

Use separate rows for elements that overlap in time. Include every distinct planned graphic, overlay and visual insert; do not collapse them into vague notes such as “graphics throughout”. Preserve clean frames where no overlay is needed.

### Example structure

| Timecode | Trigger | Element / exact on-screen text | Position / layer | Motion / exit | Asset / notes |
| --- | --- | --- | --- | --- | --- |
| 00:00.000–00:02.000 | Opening hook | Main title: “[approved hook]” | Upper safe zone, above captions | Pop-in, hold, fade | Text-only |
| 00:02.000–00:05.000 | Speaker says “[key phrase]” | Keyword highlight: “[keyword]” | Beside speaker, not over face | Short scale-up, fade | Sync to word |
| 00:05.000–00:09.000 | New explanatory point | Icon + label: “[label]” | Right-side callout area | Slide-in, hold, slide-out | Approved icon |
| 00:09.000–00:13.000 | Demonstration begins | Screenshot / visual insert | Secondary layer; preserve speaker context | Cut or soft reveal | Name source asset |
| 00:13.000–00:15.000 | Final spoken CTA | CTA: “[approved CTA]” | Lower safe zone, clear of captions | Fade-in, hold to end | Exact approved wording |

The example is illustrative only. Determine actual times and content from the source video, the approved transcript, the approved brief and chosen style.

### Completeness and quality rules
- Cover the full video duration, including hook, body, transitions and CTA.
- Show both appearance and disappearance for each timed element.
- Synchronise emphasis graphics with the correct word/phrase or visual event.
- Keep captions distinguishable from added graphic copy; avoid unnecessary duplication. Subtitle text and line timing remain governed by the separately approved subtitle version.
- Respect platform safe zones, keep faces and important objects visible, and prevent collisions between captions, overlays and UI elements.
- Maintain visual hierarchy and intentional visual pacing. Do not animate every word or decorate every sentence.
- If a transcript or visual timing is uncertain, flag the uncertainty rather than fabricating exact timing.
- On revisions, update affected Graphic Plan rows and render version together. Return the updated plan with the new MP4.

Do not require a separate user approval for every routine graphic element. Follow the approved style/effects preset; ask only when a material choice is ambiguous or would change an approved global style.

## Animation and motion — preserve existing source logic
Use 02_Animation_and_Motion/ANIMATION-LOGIC-PROMPT.pdf as the source of animation principles and motion-effects-pack.tsx as reusable source code to inspect and test.

Preserve five animation layers, word-level timing, semantic visualisation of speech, verb-first animation descriptions, reusable objects, explanatory animated UI sequences, virtual camera movement, lists/comparisons/dialogues, quantity animations, CTA treatment, collision/safe-zone prevention and rendering validation.

The visual design system governs appearance. The animation engine governs what happens and when. The audio engine governs sound levels. The renderer executes the validated plan. Visuals must clarify or reinforce meaning, not decorate every sentence. The speaker remains dominant.

Inspect Remotion dependencies, compatibility and render behaviour before using TSX. A source component is not an installed production plugin.

## Reusable style and effects library
Maintain separately approved presets for base editing style, captions, highlight effects, transitions, camera movement, sound design, pacing and format-specific variants. When the user says “save this effect/style”, show the proposed preset and store it only after explicit approval. A one-video override must not mutate the global default. Store private user presets in private profile storage or protected backend records.

## Audio
Priority: main voice first. Preserve the original audio unless the user requests a change. Do not add background music or a new soundtrack by default; add music only when the user explicitly asks for it. If the source already contains music, assess and balance that existing audio without adding another track. Keep speech intelligible and dominant; prevent clipping and distracting loudness changes. Track asset provenance and do not use unlicensed music.

## Rendering and delivery
Rendering is invisible to the user but technically required. Use the existing stack where suitable; consider FFmpeg for deterministic media operations and Remotion for motion after verifying hosting and compatibility. Render a valid vertical MP4, preserve sync and frame rate, mux audio correctly, run QC and deliver the file through the supported chat host as an attachment. Do not create an end-user rendering UI.

## Revisions and quality assurance
Convert natural-language requests into validated edits against the current job/version. If the target is ambiguous, ask one short question. Preserve unrelated decisions. Before any re-render, check whether the revision changes the approved subtitle version; if it does, repeat the subtitle review and approval gate. If not, retain the current approval. Update the Graphic Plan for every affected visual/timecode change. Render only after all required approvals remain valid, then return the new MP4 and updated Graphic Plan in the same chat. Do not claim completion until render and delivery succeed.

Test private Drive access, revoked permissions, expired channels, duplicate events, incomplete uploads, invalid/large/corrupt files; Ukrainian/English/Polish and mixed-language speech where feasible; transcript accuracy and uncertainty markers; full subtitle review display, user corrections, explicit approval, no-subtitles decision, backend render lock, approval invalidation after edits, subtitle timing/line-break fidelity; Graphic Plan completeness and timecode accuracy, entry/exit coverage, overlapping layers, safe zones, overlay collisions, speaker framing, voice dominance, no-added-music-by-default behaviour, clipping, render duration/resolution, black frames, sync, MP4/Graphic Plan consistency, attachment delivery, retry/cleanup, saved styles and revisions.

Mark each check PASS / FAIL / NOT RUN. Distinguish automated tests from manual playback review. Never invent results.

## Security and development phases
Use scoped Google OAuth, validate every URL/file, enforce size/duration limits, use private short-lived storage, sanitize errors, rate-limit webhooks, protect jobs by owner, clean files after success/expiry, keep credentials only in environment secrets and never commit videos or tokens.

Phases: (0) host proof of concept for proactive approval and MP4 attachment, (1) repository audit and documentation, (2) Drive ingestion and initial job approval, (3) AI analysis/transcription and mandatory subtitle approval gate, (4) Edit Plan and Graphic Plan finalisation plus editing/motion/captions/audio/presets, (5) rendering/QC/chat delivery with backend render lock, (6) revisions/resilience/retention/security, (7) acceptance tests and honest release report.

Do not proceed to full build until the proof of concept validates the required chat experience. Do not build a separate end-user editor as a workaround without the owner's approval.
