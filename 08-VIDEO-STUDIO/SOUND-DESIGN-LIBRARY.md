# Video Studio — Sound Design & SFX Library

## Purpose

Define a restrained, reusable sound vocabulary for visual events in Reels. The sound design supports the speaker; it must never compete with the main voice.

**Evidence boundary:** the 16 reference MP4s have AAC stereo audio streams, but this reference pass did not identify individual sound effects by listening and logging their exact timecodes. The categories below are proposed options for future editing, not claims that a specific effect was heard in a particular reference video. Add reference-specific sound observations only after a direct audio review.

## 1. Non-negotiable audio hierarchy

1. Main speaker voice is the primary audio element.
2. Preserve original source audio unless the user requests a change.
3. Do not add background music or a new soundtrack unless explicitly requested.
4. Existing music in the source may be balanced, reduced or preserved as appropriate; do not add a second music track by default.
5. Sound effects are selective accents, not a sound on every animation.
6. Prevent clipping, sudden loudness jumps, harsh high frequencies and effects that mask speech.
7. Track sound-asset source and licence/provenance. Do not use unlicensed music or SFX assets.
8. If the source audio quality is poor, state the limitation and use only supported repair methods. Do not claim perfect restoration.

## 2. Proposed SFX categories

### Whoosh / Swish
**Use for:** movement of cards, large text, objects, panels, swipe/slide transitions or purposeful fast movement.

**Avoid:** adding a whoosh to every cut, using a long noisy tail under speech, or synchronising it to movement that is barely visible.

### Click / Tap
**Use for:** buttons, switches, interface interaction, selected controls, small markers or a deliberate pointer action.

**Avoid:** repeated machine-gun clicking or using interface sounds for non-interface objects without reason.

### Pop / Plop
**Use for:** small cards, stickers, labels, icons or objects appearing.

**Avoid:** using a pop on every subtitle word or on complex objects that require a different sound character.

### Soft Impact / Hit
**Use for:** a key visual reveal, large number, main statement, important card or turning point.

**Avoid:** overly cinematic impacts for routine text or speech emphasis.

### Notification
**Use for:** message or alert UI when the visual shows an actual or clearly illustrative notification.

**Avoid:** implying that a real message or event occurred when the graphic is only illustrative.

### Paper / Page Flip
**Use for:** documents, notes, pages, book references or presentation-card movement.

**Avoid:** applying a paper sound to generic slides that do not resemble paper or page movement.

### Typing / Keyboard
**Use for:** a typing sequence, screen recording, written message or visible keyboard interaction.

**Avoid:** continuous typing ambience when no typing is shown.

### Camera / Shutter
**Use for:** a photo capture or a purposeful transition into a photograph.

**Avoid:** adding a shutter to a static image simply because it is a photo.

### Ambient Texture
**Use for:** subtle environmental detail when the scene genuinely benefits from atmosphere.

**Avoid:** layering ambience over clean dialogue without a clear reason.

### Riser / Drop
**Use for:** a build-up to a meaningful reveal or a designed transition into a major visual moment.

**Avoid:** using a riser/drop for every section or creating false drama.

## 3. Sound event plan

Create a separate **Sound Design Plan** with timecodes. Do not add sound effects as a fifth column to the user's mandatory four-column Graphic Plan.

| # | Time | Visual trigger | Sound / asset | Mix note |
|---|---|---|---|---|
| 1 | 0:02.4 | Headline enters | Soft impact | Brief, below voice |
| 2 | 0:05.0 | Card slides into frame | Whoosh | Short tail |
| 3 | 0:08.2 | UI button appears | Click | Light accent |
| 4 | 0:12.0 | Cut to B-roll | Swish | Sync to transition |

This table is an example of structure only. Use actual events from the current edit; if no SFX is needed, explicitly state “No additional SFX”.

## 4. Synchronisation rules

- Tie each sound to a visible event or deliberate audio moment.
- Align the main transient with the keyframe/visual trigger, not arbitrarily before or after it.
- Respect speech consonants and important vocal emphasis; avoid masking them.
- Use varied sound types; do not repeat the same whoosh/pop without purpose.
- Allow clean silence when the voice and visuals are sufficient.
- Avoid abrupt cut-offs; control tails and fades.
- Do not add sound to every motion-graphic entrance.

## 5. Mixing and technical checks

The main voice must remain clear and intelligible. For each job:
- inspect audio loudness and peaks;
- check clipping and distortion;
- listen for abrupt source-volume changes and background noise;
- check voice/effect masking;
- check stereo balance and channel integrity;
- ensure each SFX has a deliberate level and tail;
- preserve original sound ambience where appropriate;
- confirm the output audio is synchronised with the picture.

Exact loudness targets and processing settings should be configurable by the production pipeline and distribution requirements. Do not invent a measured LUFS/peak result. Record actual QC values only when the tool reports them.

## 6. Music policy

No new background music by default. Only add music when the user explicitly requests it. If the user requests music, confirm the intended mood/tempo only when that is not already clear, source properly licensed music, preserve voice priority and document the asset provenance.

## 7. Approval and preset rules

Routine SFX choices that follow an already approved style may be included in the Sound Design Plan without asking the user to approve every click or whoosh individually.

Ask for approval when:
- adding music;
- changing the global sound style;
- introducing an unusual or prominent sound treatment;
- using a recognisable sound/logo/voice or an asset with unclear rights;
- substantially changing the original audio.

A one-video override never changes the global default. Store reusable private presets only in approved private profile storage or protected backend records.
