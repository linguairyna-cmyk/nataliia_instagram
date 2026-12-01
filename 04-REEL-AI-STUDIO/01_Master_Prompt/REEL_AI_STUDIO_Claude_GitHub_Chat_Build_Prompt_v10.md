# REEL AI STUDIO — CLAUDE CHAT-BASED VIDEO EDITING AGENT
## Canonical Build Master Prompt v10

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
4. The user confirms or declines.
5. The backend downloads the source to protected temporary storage and analyses speech, visuals and audio.
6. AI creates an edit plan using approved styles and effects.
7. The rendering engine automatically edits the video.
8. The backend performs quality checks.
9. The finished MP4 is returned as a file attachment in the same chat.
10. The user can request changes in natural language; a new version is rendered and returned in that same chat.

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
Implement tool capabilities following repository naming conventions: retrieve pending videos; approve/reject a pending video; retrieve durable job status; request a revision; retrieve approved style presets; propose/approve a preset update; deliver a completed MP4 as a chat attachment.

Use durable asynchronous states: DETECTED, PENDING_APPROVAL, REJECTED, DOWNLOADING, VALIDATING, ANALYSING, BUILDING_EDIT_PLAN, GENERATING_ASSETS, RENDERING, QUALITY_CHECK, READY_FOR_DELIVERY, DELIVERING, COMPLETED, FAILED, EXPIRED.

The job record must include source file ID/metadata, user/project ownership, approval timestamp, style profile reference, edit-plan/render versions, stage/progress, temporary storage references, QC and delivery results, cleanup status, retries and safe error details. Jobs must be idempotent.

## Video analysis and editing intelligence
Analyse file metadata, resolution, frame rate, duration and orientation; identify spoken language; transcribe speech and word timestamps where supported; detect pauses, fillers, repeated words and candidate cuts; analyse meaning, emphasis, contrast and story; inspect framing, gestures and composition; assess audio quality and existing music.

The interface language is Ukrainian by default, but the speaker's language must be detected rather than assumed. Do not translate subtitles automatically. Preserve meaning and flag uncertain transcription rather than inventing words.

Keep the speaker central. Create an internal edit plan covering clip segments/timecodes, cuts, pacing, virtual camera moves, subtitles, motion graphics, transitions, B-roll, sound design, colour and CTA. This plan is backend implementation data, not a user-facing timeline. Use approved styles by default; ask only when the request is materially ambiguous or would establish a new global style.

## Animation and motion — preserve existing source logic
Use 02_Animation_and_Motion/ANIMATION-LOGIC-PROMPT.pdf as the source of animation principles and motion-effects-pack.tsx as reusable source code to inspect and test.

Preserve five animation layers, word-level timing, semantic visualisation of speech, verb-first animation descriptions, reusable objects, explanatory animated UI sequences, virtual camera movement, lists/comparisons/dialogues, quantity animations, CTA treatment, collision/safe-zone prevention and rendering validation.

The visual design system governs appearance. The animation engine governs what happens and when. The audio engine governs sound levels. The renderer executes the validated plan. Visuals must clarify or reinforce meaning, not decorate every sentence. The speaker remains dominant.

Inspect Remotion dependencies, compatibility and render behaviour before using TSX. A source component is not an installed production plugin.

## Reusable style and effects library
Maintain separately approved presets for base editing style, captions, highlight effects, transitions, camera movement, sound design, pacing and format-specific variants. When the user says “save this effect/style”, show the proposed preset and store it only after explicit approval. A one-video override must not mutate the global default. Store private user presets in private profile storage or protected backend records.

## Audio
Priority: main voice first, background music second, sound effects third. Keep speech intelligible and dominant; duck music under speech; prevent clipping and distracting loudness changes. Preserve original speech unless explicitly requested otherwise. Track asset provenance and do not use unlicensed music.

## Rendering and delivery
Rendering is invisible to the user but technically required. Use the existing stack where suitable; consider FFmpeg for deterministic media operations and Remotion for motion after verifying hosting and compatibility. Render a valid vertical MP4, preserve sync and frame rate, mux audio correctly, run QC and deliver the file through the supported chat host as an attachment. Do not create an end-user rendering UI.

## Revisions and quality assurance
Convert natural-language requests into validated edits against the current job/version. If the target is ambiguous, ask one short question. Preserve unrelated decisions, render a new version and return it to the same chat. Do not claim completion until render and delivery succeed.

Test private Drive access, revoked permissions, expired channels, duplicate events, incomplete uploads, invalid/large/corrupt files; Ukrainian/English/Polish and mixed-language speech where feasible; word timing, safe zones, overlays, speaker framing, voice dominance, music ducking, clipping, render duration/resolution, black frames, sync, attachment delivery, retry/cleanup, saved styles and revisions.

Mark each check PASS / FAIL / NOT RUN. Distinguish automated tests from manual playback review. Never invent results.

## Security and development phases
Use scoped Google OAuth, validate every URL/file, enforce size/duration limits, use private short-lived storage, sanitize errors, rate-limit webhooks, protect jobs by owner, clean files after success/expiry, keep credentials only in environment secrets and never commit videos or tokens.

Phases: (0) host proof of concept for proactive approval and MP4 attachment, (1) repository audit and documentation, (2) Drive ingestion and approval, (3) AI analysis and edit plan, (4) editing/motion/captions/audio/presets, (5) rendering/QC/chat delivery, (6) revisions/resilience/retention/security, (7) acceptance tests and honest release report.

Do not proceed to full build until the proof of concept validates the required chat experience. Do not build a separate end-user editor as a workaround without the owner's approval.
