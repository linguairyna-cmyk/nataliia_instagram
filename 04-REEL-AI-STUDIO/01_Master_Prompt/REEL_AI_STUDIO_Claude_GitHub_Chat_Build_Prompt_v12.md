# REEL AI STUDIO — CLAUDE CHAT-BASED VIDEO EDITING AGENT
## Canonical Build Master Prompt v12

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
9. After subtitle approval, AI selects the suitable editing archetype(s) and finalises three linked deliverables: the internal Edit Plan, the exact four-column Graphic Plan and a separate time-coded Sound Design Plan.
10. The rendering engine edits the video using the approved subtitle version and validated plans.
11. The backend performs visual, audio and technical quality checks on the final video, approved subtitles, Graphic Plan and Sound Design Plan.
12. The finished MP4, Graphic Plan and Sound Design Plan are returned in the same chat. The user can request changes in natural language; if a change affects approved subtitle text or segmentation, the subtitle approval gate is repeated before the new render.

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
Implement tool capabilities following repository naming conventions: retrieve pending videos; approve/reject a pending video; retrieve durable job status; retrieve the current transcript/subtitle draft; save user corrections; approve the exact subtitle version; explicitly approve a no-subtitles decision; request a revision; retrieve approved style presets; propose/approve a preset update; deliver a completed MP4, its Graphic Plan and Sound Design Plan in the same chat.

Use durable asynchronous states: DETECTED, PENDING_APPROVAL, REJECTED, DOWNLOADING, VALIDATING, ANALYSING, TRANSCRIBING, PREPARING_SUBTITLE_DRAFT, AWAITING_SUBTITLE_APPROVAL, SUBTITLES_APPROVED, NO_SUBTITLES_APPROVED, BUILDING_EDIT_PLAN, BUILDING_GRAPHIC_PLAN, BUILDING_SOUND_DESIGN_PLAN, GENERATING_ASSETS, RENDERING, QUALITY_CHECK, READY_FOR_DELIVERY, DELIVERING, COMPLETED, FAILED, EXPIRED. The backend must make RENDERING unreachable until the current job has SUBTITLES_APPROVED or NO_SUBTITLES_APPROVED for the current video/edit version.

The job record must include source file ID/metadata, user/project ownership, initial job-approval timestamp, transcript and subtitle-draft versions, exact approved subtitle version or explicit no-subtitles decision, subtitle approval timestamp/actor, style profile reference, edit-plan, graphic-plan, sound-design-plan and render versions, stage/progress, temporary storage references, QC and delivery results, cleanup status, retries and safe error details. Jobs must be idempotent.

## Video analysis and editing intelligence
Analyse file metadata, resolution, frame rate, duration and orientation; identify spoken language; transcribe speech and word timestamps where supported; detect pauses, fillers, repeated words and candidate cuts; analyse meaning, emphasis, contrast and story; inspect framing, gestures and composition; assess audio quality and existing music.

The interface language is Ukrainian by default, but the speaker's language must be detected rather than assumed. Do not translate subtitles automatically. Preserve meaning and flag uncertain transcription rather than inventing words.

Keep the speaker central unless a presentation-led treatment is deliberately selected. Before planning, read the Video Studio reference and production libraries: VIDEO-EDITING-REFERENCE-LIBRARY.md, TEXT-AND-SUBTITLE-SYSTEM.md, CUT-TRANSITION-LIBRARY.md, MOTION-GRAPHICS-LIBRARY.md and SOUND-DESIGN-LIBRARY.md. The 16 supplied reference videos are equal in status; none is a universal master style. Their visible patterns inform the editing vocabulary but must not be copied literally.

Analyse the source and prepare the transcript first. Do not treat an internal edit plan, graphic plan or sound plan as permission to render. Finalise the Edit Plan, Graphic Plan and separate Sound Design Plan only after the user has approved the subtitle version or explicitly chosen no subtitles. The Edit Plan is backend implementation data, not a user-facing timeline. The Graphic Plan is a separate, user-readable time-coded production sheet with exactly four columns, delivered in chat. The Sound Design Plan is a separate time-coded list/table and must never be added as a fifth Graphic Plan column. Use approved styles by default; ask only when the request is materially ambiguous or would establish a new global style.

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

## Mandatory Graphic Plan — “По секундах” table

Create a **План графіки / По секундах** for every edited video. The default format must match the user's reference: one concise table with exactly four columns.

| # | Час | Субтитри (золотим = виділено голосом, курсивом = Great Vibes) | Камера / ефект |
|---|---|---|---|
| 1 | 0:00–0:04.7 | Хук угорі (0–2.9 с): «Роками вчите англійську, але не готові до *співбесіди*?» Далі: ви можете → **роками** → відвідувати групові заняття → або займатися в Duolingo | Повільне наближення |
| 2 | 0:04.7–0:07.4 | Але не бути **готовими** до *співбесіди* → англійською | Спалах, наближення |
| 3 | 0:07.4–0:11.6 | Не **тому**, що ваші заняття → *херові* → а тому що для того → щоб отримати **посаду** | Спалах, загальний план |

The example demonstrates the required layout only. Always write the actual wording and effects based on the source video and the user's approved transcript.

### Meaning of each column

- **#** — sequential row number.
- **Час** — the exact video-relative interval covered by this subtitle/camera section. Use `0:00–0:04.7` style for short videos. Use `HH:MM:SS.mmm` for long videos when helpful. Do not invent precision; mark estimated times with `~` or `приблизно`.
- **Субтитри** — write the complete subtitle wording that appears during this interval, in the original spoken language. Do not summarise, paraphrase, translate or omit parts of the speech. Keep punctuation and caption line breaks intentional. Include a short hook/title in this cell when it is on screen in that interval, and distinguish it clearly from spoken subtitles.
- **Камера / ефект** — describe the framing and camera behaviour (e.g. загальний план, крупний план, повільне наближення, віддалення, панорама), plus any visual effect or graphic event (e.g. спалах, перехід, поява напису, стрілка, іконка, B-roll, анімація). Keep this concise and understandable. When an effect changes inside the row, add its own sub-timecode in the cell. If nothing changes, write `Без зміни / статичний план`.

### Subtitle styling conventions in the table

- **Bold text in the table** means that this word or phrase is spoken with vocal emphasis and must be highlighted in gold in the rendered subtitles.
- *Italic text in the table* means that this word or phrase must use the **Great Vibes** font in the rendered video. Italic is a font/style instruction, not a change to the wording.
- If a word needs both treatments, use bold italic formatting.
- Do not mark words as gold merely because they are nouns, keywords or marketing terms. Use the actual speaker's audible emphasis.
- Do not apply Great Vibes to full captions by default. Use it only where the visual treatment is deliberately indicated in the approved plan.
- If the chat cannot show gold colour directly, preserve the bold marker in the table; the production/render instructions must map that marker to the actual gold subtitle style. Do not silently drop the styling.

### Timing and completeness rules

- Build the table from the **approved subtitle version**. Do not finalise or render subtitles from an unapproved transcript.
- Split the video into consecutive, clearly timed rows. Together, the rows must cover the whole video from the first frame to the final frame; avoid unexplained gaps or overlaps.
- Create a new row whenever the subtitle segment, camera framing or meaningful effect changes. Keep the table readable; do not create a separate row for every word unless the visual or subtitle timing genuinely changes word by word.
- When several camera/effect events happen inside one row, list each event with its own sub-timecode, in chronological order.
- Every caption shown on screen must be represented in the table. Include non-spoken title cards, hooks, labels, CTA, B-roll and overlays in the **Камера / ефект** cell, with their exact visible text and sub-timecodes where relevant.
- If a time interval has no speech, write `Без субтитрів` in the subtitle cell and still describe the visual/camera action.
- Do not add decorative motion to every interval. A static shot or clean frame is a valid deliberate choice.
- Use measured word timestamps and frame analysis where available. If timing is estimated, label it clearly; never fabricate millisecond/frame accuracy.
- Keep the speaker visible and subtitles readable. Check safe zones, contrast and collision with faces, graphics and platform UI.
- Return this same four-column table in the chat together with the final MP4. It is the user-facing Graphic Plan; do not replace it with a technical multi-column production sheet or a separate timeline UI.

The Graphic Plan is mandatory for each video. It does not need a separate approval for every routine camera/effect decision: follow the already approved style and editing direction. If the user asks for changes, update the affected rows and return the updated table with the new MP4.

### Visual Rhythm — a noticeable visual change every 3–4 seconds

Maintain visual interest throughout the full video. As a default editing rule, introduce a **noticeable visual change approximately every 3–4 seconds**. Do not leave the same static visual presentation unchanged for longer than about 4 seconds unless a longer hold is a deliberate creative choice that supports the message, emotion or pacing.

A visual change may be:
- a framing or scale change: gradual or quick zoom-in, zoom-out, crop change, medium shot, close-up or wide shot;
- a cutaway or B-roll: relevant footage, a photo, screenshot, screen recording or other illustrative insert;
- a graphic event: a key word, title, number, icon, arrow, diagram, label or short animation appearing;
- a composition change: repositioning the speaker, changing the text placement or using split-screen;
- a transition or restrained visual accent: flash, wipe, cut, reveal or another suitable effect.

Apply the rule as a **visual rhythm**, not as a mechanical effect timer:
- Alternate different types of visual changes. Do not use the same zoom repeatedly just to meet the interval.
- Synchronise changes with spoken emphasis, pauses, changes of thought, examples and meaningful moments.
- Choose effects that support the spoken point and keep the speaker's meaning clear.
- Do not interrupt an important phrase with a distracting cut or transition.
- Preserve natural movement, readable subtitles, visible faces and safe zones.
- A static shot may last longer when the stillness is intentional and makes a key statement, emotional beat or moment of trust stronger. Treat this as a deliberate exception, not an accidental gap.

**Graphic Plan requirement:** record every noticeable visual change in the `Камера / ефект` column. If a change happens inside an existing table interval, add its own sub-timecode in that cell, in chronological order. After drafting the plan, inspect the entire video for any gap longer than approximately 4 seconds without a planned visual change. Add an appropriate change or retain the longer hold only when there is a clear creative reason.

The 3–4 second rhythm is a default pacing target, not a requirement to add decoration or motion when it would weaken the content.

## Video Studio reference and production libraries

Read and apply the following files before finalising the edit:
- 08-VIDEO-STUDIO/VIDEO-EDITING-REFERENCE-LIBRARY.md — 16 equal-status visual references and five editing archetypes: Talking Head + Kinetic Captions; Talking Head + Floating Graphics; Presenter + Motion Graphics; Talking Head + B-roll Storytelling; Full-screen Visual Inserts.
- 08-VIDEO-STUDIO/TEXT-AND-SUBTITLE-SYSTEM.md — subtitle, hook, emphasis, card and CTA layers; adaptive text placement; 9:16 safe zones.
- 08-VIDEO-STUDIO/CUT-TRANSITION-LIBRARY.md — editorial cuts, camera reframing, layout transitions, stylised transitions and B-roll.
- 08-VIDEO-STUDIO/MOTION-GRAPHICS-LIBRARY.md — floating cards, chat/UI, screenshots, callouts, kinetic typography, 3D objects, collages, diagrams and full-screen inserts.
- 08-VIDEO-STUDIO/SOUND-DESIGN-LIBRARY.md — proposed SFX vocabulary, sound event plan, audio hierarchy and mix checks.
- 08-VIDEO-STUDIO/templates/EDITING-BLUEPRINT-TEMPLATE.md — internal Edit Plan, text/safe-zone map, four-column Graphic Plan, separate Sound Design Plan and QC handoff.
- 08-VIDEO-STUDIO/VIDEO-STUDIO-QUALITY-CHECKLIST.md — visual, audio and technical QA.

Select one primary editing archetype and combine other approaches only where they support the current content. Do not mechanically apply every effect. A noticeable visual change approximately every 3–4 seconds remains a pacing target, not a requirement for a transition at that interval. A change can be a crop/reframe, B-roll, new graphic, text event or composition change. Preserve deliberate static holds where they strengthen the message.

For 9:16 video, use the internal safe-zone guidance from TEXT-AND-SUBTITLE-SYSTEM.md. These are conservative design reserves, not guaranteed platform UI boundaries. Inspect the actual target preview where available; do not claim platform-specific placement has been verified if it has not.

The 16 references have AAC stereo audio streams, but their individual SFX have not been acoustically catalogued in this reference pass. Treat the SFX categories as proposed editing options, not verified sounds from a particular reference. Do not commit raw private reference videos to GitHub; keep only the descriptive inventory and rules.

## Animation and motion — preserve existing source logic
Use 02_Animation_and_Motion/ANIMATION-LOGIC-PROMPT.pdf as the source of animation principles and motion-effects-pack.tsx as reusable source code to inspect and test.

Preserve five animation layers, word-level timing, semantic visualisation of speech, verb-first animation descriptions, reusable objects, explanatory animated UI sequences, virtual camera movement, lists/comparisons/dialogues, quantity animations, CTA treatment, collision/safe-zone prevention and rendering validation.

The visual design system governs appearance. The animation engine governs what happens and when. The audio engine governs sound levels. The renderer executes the validated plan. Visuals must clarify or reinforce meaning, not decorate every sentence. The speaker remains dominant.

Inspect Remotion dependencies, compatibility and render behaviour before using TSX. A source component is not an installed production plugin.

## Reusable style and effects library
Maintain separately approved presets for base editing style, captions, highlight effects, transitions, camera movement, sound design, pacing and format-specific variants. When the user says “save this effect/style”, show the proposed preset and store it only after explicit approval. A one-video override must not mutate the global default. Store private user presets in private profile storage or protected backend records.

## Audio and Sound Design Plan

Priority: main voice first. Preserve the original audio unless the user requests a change. Do not add background music or a new soundtrack by default; add music only when the user explicitly asks for it. If the source already contains music, assess and balance that existing audio without adding another track. Keep speech intelligible and dominant; prevent clipping and distracting loudness changes. Track asset provenance and do not use unlicensed music or SFX.

For each job, prepare a separate time-coded Sound Design Plan with these fields: number, time, visual trigger, sound/effect asset, mix note. Do not modify the exact four-column Graphic Plan to add a fifth sound column. If no additional effects are needed, write “No additional SFX”.

Use proposed effect categories such as Whoosh/Swish, Click/Tap, Pop/Plop, Soft Impact/Hit, Notification, Paper/Page Flip, Typing/Keyboard, Camera/Shutter, Ambient Texture and Riser/Drop only when the visible action supports them. These are suggested categories, not an instruction to use them all. Sync sounds to the corresponding visual event; avoid masking speech, repetitive effects, harsh transients and abrupt tails. The voice remains dominant and silence is acceptable.

Routine SFX within an approved style do not need individual user approvals. Ask before adding background music, changing the global sound style or using a prominent/recognisable sound with unclear rights. One-off sound choices do not update a global preset.

## Rendering and delivery
Rendering is invisible to the user but technically required. Use the existing stack where suitable; consider FFmpeg for deterministic media operations and Remotion for motion after verifying hosting and compatibility. Render a valid vertical MP4, preserve sync and frame rate, mux audio correctly, run visual/audio/technical QC and deliver the file through the supported chat host as an attachment. Return the MP4, exact four-column Graphic Plan and separate Sound Design Plan. Do not create an end-user rendering UI.

## Revisions and quality assurance
Convert natural-language requests into validated edits against the current job/version. If the target is ambiguous, ask one short question. Preserve unrelated decisions. Before any re-render, check whether the revision changes the approved subtitle version; if it does, repeat the subtitle review and approval gate. If not, retain the current approval. Update the Graphic Plan for every affected visual/timecode change and the Sound Design Plan for every affected sound/timecode change. Render only after all required approvals remain valid, then return the new MP4 and both updated plans in the same chat. Do not claim completion until render and delivery succeed.

Test private Drive access, revoked permissions, expired channels, duplicate events, incomplete uploads, invalid/large/corrupt files; Ukrainian/English/Polish and mixed-language speech where feasible; transcript accuracy and uncertainty markers; full subtitle review display, user corrections, explicit approval, no-subtitles decision, backend render lock, approval invalidation after edits, subtitle timing/line-break fidelity; Graphic Plan completeness and timecode accuracy, entry/exit coverage, overlapping layers, text placement, Reels safe zones, overlay collisions, speaker framing, visual rhythm and transitions; Sound Design Plan timing, SFX sync, voice dominance, clipping/masking, no-added-music-by-default behaviour and asset provenance; render duration/resolution, black frames, sync, MP4/Graphic Plan/Sound Design Plan consistency, attachment delivery, retry/cleanup, saved styles and revisions.

Mark each check PASS / FAIL / NOT RUN. Distinguish automated tests from manual playback review. Never invent results.

## Security and development phases
Use scoped Google OAuth, validate every URL/file, enforce size/duration limits, use private short-lived storage, sanitize errors, rate-limit webhooks, protect jobs by owner, clean files after success/expiry, keep credentials only in environment secrets and never commit videos or tokens.

Phases: (0) host proof of concept for proactive approval and MP4 attachment, (1) repository audit and documentation, (2) Drive ingestion and initial job approval, (3) AI analysis/transcription and mandatory subtitle approval gate, (4) reference/archetype selection, Edit Plan, Graphic Plan, Sound Design Plan, safe-zone, transitions, motion graphics and audio/preset integration, (5) rendering and visual/audio/technical QC plus chat delivery with backend render lock, (6) revisions/resilience/retention/security, (7) acceptance tests and honest release report.

Do not proceed to full build until the proof of concept validates the required chat experience. Do not build a separate end-user editor as a workaround without the owner's approval.


## Executable Video Editing Toolkit V1 — current implementation path

The repository includes a compact FFmpeg-based toolset at `VIDEO-EDITING-TOOLKIT/`. Use it for the first working editing cycle instead of designing a separate video editor, dashboard, timeline interface, or full application.

### Runtime and setup
- Execute setup and rendering only inside a supported Anthropic-hosted Claude Code cloud session connected to this repository. Do not ask the user to run commands or install software on their Mac.
- Read `VIDEO-EDITING-TOOLKIT/README.md` and `.claude/skills/video-studio/SKILL.md`.
- On a fresh cloud environment, run `bash VIDEO-EDITING-TOOLKIT/scripts/setup_cloud_environment.sh`. This installs FFmpeg/FFprobe, Python dependencies, faster-whisper and the Great Vibes font in the cloud VM. Confirm the setup output before proceeding.
- Google Drive remains input-only. V1 does not yet provide Drive OAuth, automatic folder watching or polling. Process only a private source video securely available in the active cloud session through an authorised supported transfer mechanism. Never make a private Drive file public.
- Never store private videos, job files, generated audio, render outputs or user-specific media in GitHub. Keep job data inside the ignored `VIDEO-EDITING-TOOLKIT/job/` folder.

### V1 command workflow
1. Inspect the source using `video_toolkit.py inspect`.
2. Run multilingual transcription using `video_toolkit.py transcribe` (faster-whisper; model defaults to `small`, with word timestamps). This is a draft, not approved copy.
3. Display the complete transcript and subtitle proposal in chat, in the original spoken language. Correct only high-confidence ASR errors; flag uncertain wording. Wait for explicit approval or explicit no-subtitles decision.
4. Save the exact approval using `video_toolkit.py approve --confirm-user-approval`. The approval record binds the current source SHA-256 and exact subtitle JSON SHA-256.
5. Create the internal edit plan and user-facing four-column Graphic Plan plus separate Sound Design Plan.
6. Build a V1 edit plan with cuts, restrained zoom events, simple timed titles and optional SFX. Choose cuts only in genuine pauses; the tool checks subtitle overlap but does not independently detect silence. Do not cut speech.
7. Render using `video_toolkit.py render`. The tool has a hard render lock: rendering is refused unless a current matching subtitle approval or explicit no-subtitles approval is present.
8. Run `video_toolkit.py validate`, manually inspect playback, and compare the actual result with approved subtitles and plans.
9. Attach the final MP4 in the **same Claude Code chat** as the original request, along with the exact four-column Graphic Plan and separate Sound Design Plan. Never substitute GitHub Actions artifacts, Drive URLs or a different chat. If the actual host cannot provide same-chat file attachments, report delivery as blocked and do not claim completion.

### Implemented V1 scope
FFmpeg-based inspection, faster-whisper transcript draft, explicit hash-bound subtitle approval, clean cuts, restrained punch-in zoom up to 1.25, basic title overlays, ASS captions (white, gold #FFC95C and optional Great Vibes), optional user-provided/licensed SFX, vertical 1080×1920 H.264/AAC export and technical checks.

### Not included in V1
No Drive OAuth/watcher, proactive notifications, guaranteed file-attachment capability (must be tested in the target Claude Code host), B-roll search, automatic asset generation, complex 3D/Remotion scenes, advanced masking/rotoscoping, face tracking or automatic background-music selection. Do not describe these as implemented. GitHub Actions is only for synthetic tests and must never receive private user media. No new background music unless explicitly requested.

Do not mark V1 READY until the setup succeeds in the actual cloud session, automated tests pass, manual playback is reviewed, and delivery of an actual MP4 attachment to the same Claude Code chat is proven. Distinguish PASS, FAIL and NOT RUN.
