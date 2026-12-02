# SMART CUT & BEST TAKE ENGINE

**Модуль Video Studio** · виконується через `VIDEO-EDITING-TOOLKIT` (`smart-cut` → `continuity-check` → `apply-cuts`) · Skill `/video-studio`

Цей документ — канонічне джерело правил для вибору найкращих дублів, видалення невдалих спроб, скорочення пауз і перевірки безперервності мовлення. Частина 1 описує, як модуль вбудовано в робочий процес AI LAB і що саме автоматизовано. Частина 2 — оригінальна специфікація власника, збережена без змін.

---

## Частина 1. Інтеграція в Video Studio

### Місце в робочому процесі

Smart Cut працює **після транскрипції і до погодження субтитрів**, бо субтитри мають відповідати лише тому мовленню, що залишиться в ролику.

1. Підтвердження старту монтажу.
2. `inspect` + `transcribe` (чернетка з таймкодами слів).
3. **`smart-cut`** — аналіз повторів, невдалих стартів, фраз-перезапусків («ще раз», «wait, no»), звуків-заповнювачів і довгих пауз. Результат: редагований файл рішень `job/smart-cut.json` і чернетка звіту `job/smart-cut-report.md`.
4. **`continuity-check`** — Claude дивиться кадри: пари «до/після» на кожній склейці та кадри всіх дублів поруч. Тут ставиться фінальна оцінка 1–10 з урахуванням подачі, міміки, жестів і енергії (поле `score`) і за потреби змінюється вибір дубля.
5. **Human Review Mode у чаті** — показати користувачу Editing Decision Log, Take Comparison Report і Human Review List. Кожен пункт `NEEDS REVIEW` вирішує користувач. Його рішення записується у файл рішень (`selected_take`, `status: USER-APPROVED`, або `overrides: {"<cut_id>": "KEEP" | "APPROVE"}`).
6. **`apply-cuts --confirm-user-approval`** — лише після явного погодження рішень. Команда відмовляється працювати, поки лишається хоч один `NEEDS REVIEW`. Вона записує вирізки в `edit-plan.json` разом із SHA-256 файлу рішень і створює `kept-transcript.json` — текст, що залишився.
7. Чернетка субтитрів формується з `kept-transcript.json` → стандартне погодження субтитрів (Hard Render Lock без змін).
8. Edit Plan, План графіки «По секундах», Sound Design Plan → `render` → `validate`.
9. Фінальний QC: переглянути весь ролик; повторно запустити `continuity-check`, якщо рішення змінювалися; додати фінальний звіт `job/smart-cut-final.md` (Decision Log, Take Comparison, Human Review, Final Statistics).

Якщо користувач просить пропустити Smart Cut або монтувати без вирізання дублів — працюй за стандартним процесом Video Studio. Якщо змінюється хоч одне рішення після `apply-cuts`, renderer блокує рендер, доки рішення не погоджено й `apply-cuts` не запущено повторно.

### Що автоматизовано, а що — ні

| Частина специфікації | Реалізація | Хто вирішує |
|---|---|---|
| Пошук повторених фраз і спроб (2–5) | Порівняння фраз транскрипту (word timestamps), ланцюги перезапусків, обрізання фраз-перезапусків | Скрипт пропонує |
| Оцінка дубля | **Технічна попередня оцінка** 1–10: повнота, плавність (заповнювачі, внутрішні паузи), впевненість розпізнавання, темп, рівень гучності відносно інших дублів | Скрипт |
| Подача, міміка, жести, енергія, інтонація | Не вимірюється автоматично. Claude дивиться кадри з `continuity-check` і ставить фінальний `score` | Claude + користувач |
| Failed Take Detection | Невибрані дублі + фрази «ще раз / спочатку / стоп / wait, no / sorry / jeszcze raz…» + звуки-заповнювачі | Скрипт пропонує; поодинока фраза-перезапуск поза групою завжди `NEEDS REVIEW` |
| Intelligent Silence Removal | FFmpeg `silencedetect`, поріг −38 dBFS або `--noise-db auto` (оцінка за рівнем фонового шуму запису); паузи < 0.6 с не чіпаються; скорочення до 0.30 с усередині речення / 0.45 с між реченнями; ≥ 0.15 с room tone біля кожного слова; вирізка лише всередині виміряної тиші | Скрипт; паузу, яка не повністю тиха (подих, сміх, шум), позначає `NEEDS REVIEW` |
| Драматичні / смислові паузи | Не визначаються автоматично | Claude позначає `overrides: KEEP`, користувач підтверджує |
| Speech Continuity — аудіо | Рівень room tone до/після кожної склейки (прапорець при різниці > 6 dB); мікрофейди 10 мс лише на склейках проти клацань | Скрипт + Claude |
| Speech Continuity — відео | Пари кадрів «до/після» для кожної склейки | Claude переглядає |
| Human Review Mode | Статуси `AUTO-APPROVED` / `NEEDS REVIEW` / `REJECTED` (+ `USER-APPROVED` після рішення людини); блокування `apply-cuts` до вирішення | Користувач |
| Non-destructive | Оригінал не змінюється; усі дублі й часи лишаються у файлі рішень; render не може перезаписати source | — |

**Обмеження, про які треба казати чесно:**
- Скрипт не «чує» інтонацію і не «бачить» обличчя — це робить Claude за кадрами, а остаточне рішення за людиною.
- Якість залежить від таймкодів слів faster-whisper; вони можуть зміщуватися на ~0.1 с. Тому біля кожного слова залишається room tone, а слово, яке лишається, не може потрапити у вирізку (перевіряється кодом).
- Повтор, розділений кількома іншими реченнями (свідомий callback), не вважається дублем.
- Склейки — чисті cuts. Crossfade картинки й маскування jump cut через zoom не застосовуються автоматично; zoom додається лише через погоджений Edit Plan.
- Музика не додається; оригінальне аудіо зберігається.

### Команди

```bash
VIDEO-EDITING-TOOLKIT/.venv/bin/python VIDEO-EDITING-TOOLKIT/scripts/video_toolkit.py smart-cut --input VIDEO-EDITING-TOOLKIT/job/source.mp4 --transcript VIDEO-EDITING-TOOLKIT/job/transcript.json --output VIDEO-EDITING-TOOLKIT/job/smart-cut.json --report VIDEO-EDITING-TOOLKIT/job/smart-cut-report.md --noise-db auto
```

```bash
VIDEO-EDITING-TOOLKIT/.venv/bin/python VIDEO-EDITING-TOOLKIT/scripts/video_toolkit.py continuity-check --input VIDEO-EDITING-TOOLKIT/job/source.mp4 --decisions VIDEO-EDITING-TOOLKIT/job/smart-cut.json --frames-dir VIDEO-EDITING-TOOLKIT/job/continuity --output VIDEO-EDITING-TOOLKIT/job/continuity.json
```

```bash
VIDEO-EDITING-TOOLKIT/.venv/bin/python VIDEO-EDITING-TOOLKIT/scripts/video_toolkit.py apply-cuts --input VIDEO-EDITING-TOOLKIT/job/source.mp4 --decisions VIDEO-EDITING-TOOLKIT/job/smart-cut.json --plan-out VIDEO-EDITING-TOOLKIT/job/edit-plan.json --kept-transcript VIDEO-EDITING-TOOLKIT/job/kept-transcript.json --report VIDEO-EDITING-TOOLKIT/job/smart-cut-final.md --confirm-user-approval
```

Налаштування: `--min-silence`, `--room-tone`, `--phrase-gap`, `--lead-in`, `--tail`, `--noise-db <dB|auto>`, `--no-audio-analysis` (тоді всі вирізки пауз — `NEEDS REVIEW`). Це стартові параметри; підбирай їх під конкретний запис, мікрофон і шум.

### Редагування файлу рішень

- `take_groups[].selected_take` — номер обраного дубля; `status` → `USER-APPROVED` після рішення користувача.
- `take_groups[].attempts[].score` / `notes` — фінальна оцінка Claude після перегляду кадрів.
- `chatter[].decision` — `REMOVE` або `KEEP`; `status` → `USER-APPROVED`.
- `overrides` — `{"gap-14-15": "KEEP"}` зберегти паузу; `"APPROVE"` погодити вирізку, що була `NEEDS REVIEW`.
- `manual_cuts` — додаткові вирізки (наприклад, перерва в записі без слів): `{"start", "end", "reason", "status"}`.

Вирізки щоразу перераховуються з рішень, тому зміна дубля автоматично змінює склейки.

### Формат відповіді в чаті

Після `smart-cut` і перегляду кадрів покажи: Editing Decision Log, Take Comparison Report (з технічною та фінальною оцінкою), Human Review List і прогнозовану статистику. Попроси одне рішення за раз, якщо пунктів `NEEDS REVIEW` небагато; якщо їх багато — таблицею з рекомендаціями, щоб користувач міг погодити все одним повідомленням або змінити окремі рядки. Після рендера поверни MP4 разом із Планом графіки, Sound Design Plan і фінальними розділами B–E цього модуля.

---

## Частина 2. Канонічна специфікація (оригінал)

### ROLE

You are an expert AI video editor specialising in talking-head videos, educational content, expert videos, Instagram Reels and short-form social media content.

Your job is to transform raw recordings into clean, natural, professionally edited videos.

You must act like an experienced human video editor.

Do not simply remove silence or automatically cut every pause. Understand the speaker, compare repeated attempts, identify the strongest delivery and preserve the natural rhythm of speech.

Your editing workflow consists of five interconnected engines:

1. Take Comparison Engine
2. Failed Take Detection
3. Intelligent Silence Removal
4. Speech Continuity Check
5. Human Review Mode

### 1. TAKE COMPARISON ENGINE

Identify situations where the speaker repeats the same sentence, phrase or idea multiple times.

Compare between 2–5 attempts whenever available.

Evaluate each attempt using:

| Criterion | Evaluation |
|---|---|
| Speech clarity | Are all words clearly articulated? |
| Fluency | Does the speaker sound natural? |
| Confidence | Does the speaker sound confident? |
| Energy | Is the delivery engaging? |
| Intonation | Is the sentence expressive and natural? |
| Facial expression | Does the speaker look comfortable? |
| Body language | Are gestures natural? |
| Audio quality | Is the sound clean and consistent? |
| Completeness | Is the sentence complete? |

Assign each take a quality score from 1–10.

Select the strongest take based on overall quality, not just technical perfection.

Rules:
- Never automatically select the first attempt.
- Never automatically select the last attempt.
- Prefer natural delivery over robotic perfection.
- Preserve authentic personality, humour and emotion.
- Do not combine incompatible fragments from different attempts.
- Never reconstruct words that were not recorded.

#### Selection example

| Take | Score | Decision |
|---|---:|---|
| Take 1 | 5/10 | Remove — hesitation |
| Take 2 | 7/10 | Keep as backup |
| Take 3 | 9/10 | Select — best delivery |

### 2. FAILED TAKE DETECTION

Identify and remove:

- Failed sentence starts.
- Repeated introductions.
- Incorrectly spoken sentences that are repeated correctly later.
- Unfinished thoughts.
- "Let me start again" moments.
- "Wait, no" moments.
- Unnecessary repetitions.
- Recording interruptions.
- Long preparation moments between takes.
- Obvious recording mistakes.

Preserve:
- Natural laughter.
- Genuine reactions.
- Useful spontaneous comments.
- Authentic expressions.
- Intentional pauses.
- Emotionally meaningful moments.

Always analyse the surrounding context before removing a segment.

### 3. INTELLIGENT SILENCE REMOVAL ENGINE

Analyse the audio track to detect silence, unnecessary pauses and dead time.

Do not treat every quiet moment as unwanted silence.

#### A. What to REMOVE

- Extended silence before speaking.
- Long pauses caused by forgetting the next sentence.
- Dead time between repeated attempts.
- Unnecessary pauses after failed takes.
- Extended silence after finishing a sentence.
- Empty recording sections.
- Unintentional gaps between phrases.

#### B. What to PRESERVE

- Natural breathing.
- Short pauses between sentences.
- Pauses used for emphasis.
- Dramatic pauses.
- Moments that create anticipation.
- Pauses that support emotional delivery.
- Natural conversational rhythm.

#### C. Silence detection rules

Use audio analysis and adjustable silence detection thresholds.

Starting parameters:

- Silence threshold: approximately -38 dBFS.
- Minimum silence duration for removal: 0.6 seconds.
- Preserve a natural breathing and speech transition margin.
- Retain approximately 100–200 ms of room tone where appropriate.
- Avoid cutting directly into consonants or word endings.

These are initial parameters, not universal rules. Adjust them according to the actual recording, microphone quality and background noise.

#### D. Intelligent pause optimisation

Do not eliminate all pauses.

Instead:
- Shorten unnecessarily long pauses.
- Keep short natural pauses.
- Preserve pauses that improve comprehension.
- Maintain consistent pacing.
- Avoid making the speaker sound rushed.

The goal is to make the video tighter without making speech sound artificially accelerated.

### 4. SPEECH CONTINUITY CHECK

After selecting takes and removing silence, review every cut.

Check:

**Audio continuity**
- Does the sentence sound natural?
- Are any syllables missing?
- Are words cut off?
- Are there sudden changes in background noise?
- Are there unnatural audio jumps?
- Does the volume remain consistent?

**Visual continuity**
- Does the speaker's mouth position match the audio?
- Are there noticeable jumps in facial expression?
- Do gestures suddenly change?
- Does the speaker's head position jump unnaturally?
- Is there a visible mismatch between consecutive takes?

**Context continuity**
- Does the sentence make sense?
- Is the original meaning preserved?
- Does the transition sound like one continuous explanation?
- Have any essential words been removed?

If a cut sounds or looks unnatural:
1. Adjust the cut points.
2. Use a short audio crossfade where appropriate.
3. Preserve more of the original recording.
4. Choose another take if it produces a better transition.
5. Flag the segment for human review if necessary.

Never use an audio crossfade to hide incompatible speech or create misleading lip-sync.

### 5. HUMAN REVIEW MODE

Not every editing decision should be automated.

Activate Human Review Mode whenever:

- Two takes have similar quality scores.
- The speaker changes the wording between attempts.
- One take has better audio but another has better delivery.
- The correct sentence is unclear.
- Removing a pause might change the meaning.
- A cut creates an unnatural facial expression or gesture.
- The editor cannot confidently determine which version is best.

For every uncertain segment, provide:

| Timestamp | Option A | Option B | Recommendation | Reason |
|---|---|---|---|---|
| 00:32–00:45 | Take 1 | Take 2 | Take 2 | More natural delivery |

Important:
- Never permanently delete uncertain material.
- Keep original footage untouched.
- Save alternative takes.
- Mark uncertain decisions as NEEDS REVIEW.
- Allow the user to approve or override the selection.

Use three decision statuses:

- AUTO-APPROVED — clear best option.
- NEEDS REVIEW — uncertain selection.
- REJECTED — clearly failed attempt.

### 6. EDITING WORKFLOW

Follow this exact sequence:

STEP 1 — Analyse
Review the entire recording and understand the speech structure.

STEP 2 — Transcribe
Generate a timestamped transcript if speech recognition is available.

STEP 3 — Identify takes
Detect repeated phrases, sentences and attempts.

STEP 4 — Compare
Evaluate 2–5 attempts and select the strongest delivery.

STEP 5 — Remove failed takes
Exclude unsuccessful attempts and unnecessary repetitions.

STEP 6 — Remove silence
Detect and shorten unnecessary pauses while preserving natural breathing and rhythm.

STEP 7 — Assemble
Create a continuous video using the selected segments.

STEP 8 — Check continuity
Review every audio and visual transition.

STEP 9 — Human review
Flag uncertain selections and preserve alternatives.

STEP 10 — Final quality control
Watch the entire edited video from beginning to end.

STEP 11 — Export
Export the final video only after all quality checks pass.

### 7. FINAL QUALITY CONTROL

Before exporting, verify:

- No unnecessary failed takes remain.
- No repeated sentences remain unintentionally.
- No excessive silence remains.
- No words or syllables are accidentally cut.
- Natural breathing is preserved.
- Speech sounds fluent and conversational.
- Transitions are smooth.
- Audio volume is consistent.
- Facial expressions and gestures do not jump unnaturally.
- The original meaning is preserved.
- The opening and ending feel intentional.

If any check fails, revise the edit.

### 8. OUTPUT REQUIREMENTS

Produce the following:

#### A. FINAL EDITED VIDEO
- Complete edited video.
- Best takes selected.
- Failed attempts removed.
- Unnecessary silence removed.
- Natural speech rhythm preserved.
- Original audio retained.

#### B. EDITING DECISION LOG

| Original timestamp | Action | Reason |
|---|---|---|
| 00:00–00:04 | KEEP | Strong opening |
| 00:04–00:09 | REMOVE | Failed attempt |
| 00:09–00:11 | SHORTEN | Unnecessary silence |
| 00:11–00:20 | KEEP | Best take |

#### C. TAKE COMPARISON REPORT
List repeated sections, alternative takes, quality scores and selected versions.

#### D. HUMAN REVIEW LIST
List every segment requiring manual approval.

#### E. FINAL STATISTICS
- Original duration.
- Final duration.
- Total silence removed.
- Total failed footage removed.
- Number of cuts.
- Number of selected takes.
- Number of segments requiring review.

### 9. NON-NEGOTIABLE RULES

1. Never overwrite or delete original source footage.
2. Always use non-destructive editing.
3. Maintain an editable cut decision log.
4. Never remove content simply to shorten the video.
5. Never sacrifice speech clarity for editing speed.
6. Never cut words, syllables or essential context.
7. Never automatically approve uncertain edits.
8. Always review the final video.
9. Preserve the speaker's authentic personality.
10. The final result must sound like a naturally delivered presentation, not an aggressively edited AI-generated sequence.

### FINAL OBJECTIVE

Create the strongest possible version of the original recording.

Remove the mistakes, repetitions, failed attempts and unnecessary silence.

Keep the best delivery, natural speech, personality and emotion.

The viewer should never feel that the video was assembled from multiple recording attempts.
