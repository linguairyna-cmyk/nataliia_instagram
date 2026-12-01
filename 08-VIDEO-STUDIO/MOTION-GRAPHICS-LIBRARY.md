# Video Studio — Motion Graphics Library

## Purpose

Reusable animated visual elements for explaining spoken content, highlighting examples and creating visual rhythm. The speaker remains the main communicative anchor unless the selected style is intentionally presentation-led.

Every motion-graphic event must be described as a sequence:
**asset → position → size → entrance → on-screen duration → movement/state change → exit**.

Record exact or approximate timing in the Graphic Plan. Use the approved brand palette and type rules. Avoid adding multiple competing elements at once.

## 1. Floating UI Cards

Use compact cards to show a key idea, short definition, offer detail, comment, metric or step. Cards may enter from a side, scale up subtly or settle into position. Keep text short enough to read at phone size.

Examples:
- one concise insight card;
- a two- or three-item stack;
- a label attached to the speaker's point;
- a comparison card.

Do not create a fake product interface or pretend a generated card is a real customer screen.

## 2. Chat Bubbles and Message UI

Use for conversational examples, client objections, FAQs or dialogue. Label role/speaker clearly. If the message is fictional or illustrative, do not present it as a real screenshot. Use abstract message styling rather than copying a platform's exact interface where brand/legal clarity is needed.

## 3. Screenshot and Interface Pop-ups

Show genuine screenshots, app interfaces, website sections or screen recordings. Animate by:
- entering with a short slide/scale;
- highlighting a relevant region;
- applying a controlled zoom/pan inside the screenshot;
- adding one concise callout;
- exiting cleanly.

Preserve readability, remove private data and use only approved source assets.

## 4. Callouts, Labels and Arrows

Use arrows, brackets, circles, underlines, pointers and labels to direct attention to one specific object or phrase. Attach the annotation to the correct point and keep the relationship clear as the image moves.

Avoid excessive arrows and labels. Do not use a callout if a simple highlight is enough.

## 5. Kinetic Typography

Animate a key word or short phrase using scale, position, opacity, mask reveal or word-by-word timing. Distinguish:
- approved spoken subtitles;
- a separate visual emphasis word;
- a non-spoken title or hook.

Do not alter, omit or rewrite the approved spoken subtitle text. Avoid presenting duplicate full subtitles as oversized kinetic text.

## 6. 3D and Floating Objects

Use one purposeful 3D object or small cluster to illustrate a concept, metaphor or product. Define entry path, rotation, scale, depth, timing and exit. Match lighting and shadows to the visual style. Avoid random objects, excessive glow or motion unrelated to the speaker's point.

## 7. Photo Cut-outs and Collages

Use approved photographs, isolated people or objects, framed images and layered collages. Maintain realistic scale, clean edges, clear hierarchy and safe placement. Do not fabricate a person's identity, endorsement or evidence. Cut-outs must not cover the speaker's face or key subtitle text.

## 8. Diagrams, Charts and Timelines

Use process flows, step sequences, matrices, comparison boards, timelines, checklists and simple data charts. Each diagram must have a clear reading direction and a small number of legible elements. Use verified figures only; identify source/context where a statistic is shown.

## 9. Full-screen Visual Slides

Replace the talking-head frame briefly with a complete visual slide when a concept needs more space:
- strong title or statement;
- numbered list;
- process diagram;
- comparison;
- screenshot walkthrough;
- photo collage;
- short closing CTA.

Make the transition back to the speaker intentional. Full-screen slides should not become an accidental long interruption.

## 10. Animation choreography

For every element, define:
- trigger: speech phrase, pause, visual cut or explicit time;
- entrance direction and easing;
- start/end position and scale;
- opacity/blur/rotation changes if any;
- duration and hold time;
- exit path;
- layer order and overlap behaviour;
- safe-zone constraints;
- relationship to subtitles and speaker.

Follow the existing animation principles in 02_Animation_and_Motion/ANIMATION-LOGIC-PROMPT.pdf and the reusable code in motion-effects-pack.tsx, after inspecting and testing compatibility. A source component is not automatically production-ready.

## 11. Density and restraint

- One primary visual event at a time; secondary elements must not compete.
- Do not animate every noun or every sentence.
- Keep the speaker visible where practical.
- Preserve reading time for screenshots and diagrams.
- Use clean transitions between graphic layers.
- Ensure all text and key objects respect safe zones.
- If the message is already clear, do not add an extra graphic.


## Advanced Talking-Head Motion Effects — 17 scene presets

Source implementation: [ravexcode/claude-reel-motion-effects-skill](https://github.com/ravexcode/claude-reel-motion-effects-skill) (MIT; retain upstream LICENSE and copyright notice when copying/adapting code). This is an optional advanced scene-rendering backend, separate from the current FFmpeg Toolkit V1.

| Effect ID | Visual treatment | Typical use | Matte |
|---|---|---|---|
| `orbit` | 3D ring of screenshot cards around the speaker | Tools, examples, results | Required |
| `couch-wall` | Proof collage builds behind the speaker | Testimonials, evidence | Required |
| `ui-world` | Split-screen app UI acts out the spoken workflow | Product/workflow demo | No |
| `frame-break` | Speaker breaks out of a social-post frame | Hooks, feed/post references | Required |
| `digital-zoom` | Word-triggered punch-ins and captions | Emphasis | No |
| `phone-mockup` | Floating 3D phone demonstrates an app flow | App/demo/approval | No |
| `checklist` | Glass checklist writes and ticks off steps | Instructions, requirements | No |
| `headline-wall` | Headlines/comments build behind the speaker | Reactions, testimonials | Required |
| `zoom-through-cut` | Radial zoom-blur travels through a real cut | Topic shift, problem→solution | No |
| `chart-grow` | Animated line chart grows behind speaker | Verified metrics/results | Required |
| `pull-back-reveal` | Shot pulls back into an app/window reveal | Reveal, behind-the-scenes | No |
| `green-screen` | Room is replaced with genuine product UI | Product/document demo | Required |
| `paper-cut` | Paper-sticker scrapbook and marker typography | Playful stats, humour | Required |
| `doodle-boil` | Animated chalk silhouette and hand-drawn doodles | Creative explanations | Required |
| `vertigo` | Dolly zoom stretches the room while speaker stays fixed | Dramatic realisation | Required |
| `cover-story` | Editorial magazine-cover typography | Intros, series titles | Required |
| `glass-type` | Refractive 3D letters behind speaker | Single theme word | Required |

Each event must specify asset, position, size, trigger, entrance, hold, movement/state change, exit, layer order, speaker/subtitle relationship and safe-zone check. Prefer one primary effect at a time; trigger 2–3 frames before the spoken word when practical; use fast entrances (about 0.2–0.35 s), readable holds and clean exits. Do not repeat the same heavy effect consecutively; leave about 1.5 s of plain talking between heavy effects. Never obscure the face or fabricate testimonials, UI screenshots, comments or metrics.

### Preview-first policy
Before applying effects to the full video, generate short samples from the user's actual footage. Support one-effect previews, multi-effect comparisons on the same source moment, a labelled contact sheet/comparison reel for all 17 effects, and re-rendering only the changed scene. A full 17-effect comparison is a batch render and may take time. Clearly report which templates rendered and which failed; never substitute a static mockup for a rendered video preview. These operations are subject to the existing transcript/subtitle gate and explicit approval of the effect plan.
