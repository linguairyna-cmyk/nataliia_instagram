---
name: video-studio
description: >-
  Керує монтажем готових відео через чат REEL AI STUDIO: приймає відео з Google Drive,
  аналізує його, запускає погоджений монтаж і повертає готовий MP4 у цей самий чат.
---

# Video Studio — чатове керування монтажем

REEL AI STUDIO — чат-агент із невидимим для користувача монтажним backend, а не окремий вебредактор. Не створюй end-user dashboard, timeline UI, preview editor або окремий інтерфейс експорту. Користувач керує процесом природною мовою у поточному чаті.

## Google Drive — тільки input

Користувач явно підключає вихідну папку. Watcher/webhook або надійний polling виявляє новий відеофайл, перевіряє тип, розмір, доступ та унікальність і створює pending job. Після цього система має запитати в чаті: «Знайшла нове відео. Почати монтаж?» Монтаж починається тільки після явного підтвердження.

Drive event сам по собі не означає, що Claude host може надіслати proactive push у вже відкритий чат. Це потрібно довести proof of concept у конкретному host/connector. Якщо не підтримується, чітко повідом про blocker; не симулюй повідомлення і не замінюй чат іншим каналом без дозволу.

## Chat editing workflow

Перед монтажем прочитай відповідні файли з бібліотек Video Studio: референси та монтажні архетипи, текст/субтитри й safe zones, переходи, motion graphics та sound design. Усі 16 наданих користувачем відео — рівноцінні референси; не виділяй одне як головне. Не вважай запропоновані SFX підтвердженими звуками з референсів без окремого прослуховування.

Після підтвердження проаналізуй відео, аудіо, мовлення, кадри, паузи й темп; створи повну транскрипцію та чернетку субтитрів із таймкодами; покажи її користувачу й дочекайся явного погодження саме цієї версії або явного рішення не додавати субтитри. Лише після цього фіналізуй Edit Plan, Graphic Plan і окремий Sound Design Plan, запускай рендер, виконуй візуальний, аудіо та технічний QC і поверни MP4 разом із Планом графіки та Sound Design Plan у цей самий чат.

Внутрішній edit plan не є користувацьким timeline UI. Якщо запит неоднозначний або змінює суттєві творчі рішення, спитай коротке уточнення. Для стандартного затвердженого стилю не вимагай повторного погодження кожної дрібниці.

## Smart Cut & Best Take Engine — до погодження субтитрів

Для talking-head, експертних і навчальних записів із дублями, невдалими стартами чи довгими паузами застосовуй модуль [`08-VIDEO-STUDIO/SMART-CUT-BEST-TAKE-ENGINE.md`](../../../08-VIDEO-STUDIO/SMART-CUT-BEST-TAKE-ENGINE.md). Прочитай його перед монтажем такого відео.

1. Після `transcribe` запусти `smart-cut` (бажано з `--noise-db auto`), потім `continuity-check` і переглянь кадри дублів та пари кадрів на склейках.
2. Постав фінальну оцінку 1–10 кожному дублю з урахуванням подачі, міміки й жестів; технічна оцінка скрипта цього не враховує. Не обирай дубль лише за порядком (перший/останній).
3. Покажи користувачу Editing Decision Log, Take Comparison Report, Human Review List і прогнозовану статистику. Кожен `NEEDS REVIEW` вирішує користувач; не погоджуй невизначені рішення сам.
4. Лише після явного погодження рішень запусти `apply-cuts --confirm-user-approval`. Чернетку субтитрів будуй з `kept-transcript.json`, далі — стандартне погодження субтитрів.
5. Оригінальне відео не змінюється; файл рішень зберігає всі альтернативні дублі. Будь-яка зміна рішень після `apply-cuts` блокує рендер до повторного погодження.
6. Якщо користувач просить без Smart Cut — пропусти цей етап.

## Обов’язкове погодження субтитрів — до будь-якого рендера

Погодження субтитрів — це окремий етап після стартового дозволу на монтаж. Фраза «почати монтаж» не означає, що користувач погодив розпізнаний текст.

1. Визнач фактичну мову мовлення. Не перекладай автоматично, не переписуй і не покращуй фрази спікера.
2. Виправляй лише очевидні помилки розпізнавання, якщо аудіо однозначно підтверджує правильний варіант. Сумнівні слова позначай у квадратних дужках. Не вигадуй слова.
3. Покажи повну транскрипцію та чернетку субтитрів із таймкодами, пунктуацією й поділом на рядки/сегменти. Не обмежуйся фрагментом або коротким підсумком. Довгий текст можна показувати послідовними частинами, але без пропусків.
4. Запитай, чи все правильно. Дозволь виправити текст, пунктуацію, переноси рядків або сегменти, чи явно обрати варіант без субтитрів.
5. Після показу чернетки встанови статус `AWAITING_SUBTITLE_APPROVAL` і зупинись. Не запускай рендер у фоновому режимі.
6. Приймай лише чітке погодження поточної версії (наприклад, «Погоджую субтитри»). Мовчання, неоднозначна реакція або початкове підтвердження монтажу не вважаються погодженням.
7. Якщо користувач вносить правки, застосуй їх точно, покажи оновлений текст, створи нову версію й запитай погодження повторно. Якщо користувач явно відмовляється від субтитрів, запиши `NO_SUBTITLES_APPROVED`.
8. Погодження прив’язане до конкретної версії. Зміна слів, пунктуації, перекладу, переносів або сегментації скасовує попереднє погодження.
9. **Hard render lock:** backend не має дозволяти рендер, preview render, частковий MP4 чи фінальний export без чинного статусу `SUBTITLES_APPROVED` або `NO_SUBTITLES_APPROVED`. Якщо статусу немає або він застарів — job залишається на паузі.
10. Якщо після погодження правка змінює субтитри, повтори цей етап перед новим рендером. Якщо правки стосуються тільки графіки й не змінюють погоджену версію субтитрів, повторне погодження не потрібне.

## Обов’язковий План графіки — формат «По секундах»

Для кожного відео готуй **План графіки** в тому самому форматі, що й затверджений користувачем референс: компактна таблиця **рівно з чотирма колонками**.

| # | Час | Субтитри (золотим = виділено голосом, курсивом = Great Vibes) | Камера / ефект |
|---|---|---|---|
| 1 | 0:00–0:04.7 | Повний текст субтитрів для цього відрізка. **Слова, які спікер голосом виділяє, познач жирним.** *Фрази Great Vibes — курсивом.* | Повільне наближення |
| 2 | 0:04.7–0:07.4 | Наступний повний фрагмент субтитрів | Спалах, наближення |
| 3 | 0:07.4–0:11.6 | Наступний повний фрагмент субтитрів | Спалах, загальний план |

Це приклад структури, а не готовий зміст. Завжди використовуй реальний текст із погодженої транскрипції.

### Правила заповнення таблиці

- **#** — порядковий номер часового відрізка.
- **Час** — початок і кінець цього відрізка у форматі на кшталт `0:00–0:04.7`. Для довгих відео використовуй години за потреби. Не вигадуй точність: приблизні таймкоди позначай `~` або словом «приблизно».
- **Субтитри** — повний текст, який реально буде показано на екрані в цей час. Не переказуй, не скорочуй, не перекладай і не змінюй сказане. Зберігай порядок, зміст, пунктуацію та узгоджені переноси рядків. Хук, заголовок, CTA чи інший текст, що з’являється на екрані, також вкажи тут або в колонці «Камера / ефект» із точним текстом і часом.
- **Жирний текст** у таблиці означає, що спікер голосом наголошує це слово/фразу; у фінальних субтитрах цей фрагмент має бути виділений золотим.
- *Курсив* означає, що цей фрагмент має бути набраний шрифтом **Great Vibes** у фінальному відео. Це інструкція щодо шрифту, а не зміна тексту.
- Якщо слово одночасно має бути золотим і Great Vibes, використовуй ***жирний курсив***.
- Не виділяй золотим слова лише тому, що вони важливі за змістом: орієнтуйся на реальний голосовий наголос у записі.
- **Камера / ефект** — коротко опиши план камери й усі важливі візуальні дії: повільне наближення/віддалення, загальний або крупний план, панорама, спалах, перехід, зміна ракурсу, B-roll, поява графіки, іконки, стрілки, текстового акценту чи CTA.
- Якщо всередині одного часового відрізка ефект змінюється, додай короткі підтаймкоди в тій самій клітинці, наприклад: `0:02.0 — спалах; 0:03.1 — повільне наближення`.
- Якщо в цей час немає мовлення, напиши «Без субтитрів», але все одно вкажи потрібний візуальний план або ефект.
- Не додавай декор у кожен момент. Статичний кадр або відсутність ефекту — нормальне свідоме рішення.

### Часова логіка та перевірка

- Розбий відео на послідовні часові відрізки від першого до останнього кадру. Разом вони мають охоплювати весь ролик без випадкових прогалин або накладок.
- Створюй новий рядок, коли змінюється фрагмент субтитрів, план камери або суттєвий ефект. Не створюй окремий рядок для кожного слова без потреби.
- Кожен текст, який глядач побачить на екрані, має бути відображений у таблиці. Для додаткового графічного елемента вкажи точний текст і підтаймкод його появи/зникнення в колонці «Камера / ефект».
- Таймінг субтитрів має відповідати затвердженому тексту. Якщо текст змінюється після погодження, спочатку повтори погодження субтитрів, а вже потім рендер.
- Перевір, що субтитри не перекривають обличчя, важливі об’єкти, додану графіку чи елементи інтерфейсу платформи.
- Поверни саме цю чотириколонкову таблицю в чаті разом із готовим MP4. Не замінюй її розширеною технічною таблицею або окремим timeline UI.

План готуй на основі погодженого тексту та затвердженого стилю. Не вимагай окремого погодження кожного звичайного руху камери чи ефекту. Якщо користувач просить зміни, онови відповідні часові рядки й надішли нову версію Плану графіки разом із перерендереним відео.

## Sound Design Plan — окремий документ

Для кожного ролика підготуй окремий Sound Design Plan з таймкодами: візуальний тригер → SFX/аудіоактив → примітка щодо міксу. Не додавай звук п'ятою колонкою до обов'язкової чотириколонкової таблиці «По секундах».

Використовуй SOUND-DESIGN-LIBRARY.md. Можливі категорії: Whoosh/Swish, Click/Tap, Pop/Plop, Soft Impact/Hit, Notification, Paper/Page Flip, Typing/Keyboard, Camera/Shutter, Ambient Texture, Riser/Drop. Це бібліотека можливих прийомів, а не вимога використати кожен тип.

Голос завжди залишається головним. Не додавай нову фонову музику без прямого прохання користувача. SFX використовуй вибірково, синхронізуй із видимою подією, не маскуй мовлення та не додавай звук до кожної анімації. Якщо додаткові звуки не потрібні, вкажи «No additional SFX».

Рутинні SFX у межах погодженого стилю не потребують окремого погодження кожного звуку. Погодження потрібне для додавання музики, суттєвої зміни аудіостилю, помітного/незвичного звукового рішення або використання активу з невідомими правами. Поверни Sound Design Plan разом із MP4 та Планом графіки.

### Visual Rhythm — помітна зміна кожні 3–4 секунди

За замовчуванням забезпечуй **помітну візуальну зміну приблизно кожні 3–4 секунди** протягом усього ролика. Не залишай той самий статичний візуальний план незмінним довше ніж приблизно 4 секунди, крім випадків, коли довша пауза є свідомим творчим рішенням і підсилює зміст, емоцію або темп.

Візуальна зміна може бути:
- наближення, віддалення, зміна crop або плану камери;
- перебивка: тематичний B-roll, фото, скриншот чи запис екрана;
- поява ключового слова, заголовка, цифри, іконки, стрілки, схеми або короткої анімації;
- зміна композиції, позиції спікера, розташування тексту чи split-screen;
- доречний перехід, спалах або інший стриманий ефект.

Не перетворюй це правило на механічний таймер ефектів:
- чергуй різні типи змін; не використовуй той самий zoom знову й знову;
- синхронізуй візуальні події з голосовими наголосами, паузами, прикладами й переходами між думками;
- не переривай важливу фразу невдалим монтажним переходом;
- зберігай природність, читабельність субтитрів, видимість обличчя та safe zones;
- довший статичний кадр дозволений, коли він свідомо підсилює важливу думку чи емоційний момент.

**Фіксуй кожну помітну зміну в колонці «Камера / ефект».** Якщо ефект змінюється всередині одного рядка таблиці, додай власний підтаймкод у цій клітинці. Після створення Плану графіки перевір увесь ролик: не повинно бути випадкових відрізків довше приблизно 4 секунд без помітної візуальної зміни. Для довшого статичного кадру має бути зрозуміла творча причина.

## Обов’язкові бібліотеки та технічні правила

Перед роботою використовуй:
- 08-VIDEO-STUDIO/VIDEO-EDITING-REFERENCE-LIBRARY.md — 16 рівноцінних візуальних референсів і п'ять монтажних архетипів;
- 08-VIDEO-STUDIO/TEXT-AND-SUBTITLE-SYSTEM.md — типи тексту, розміщення, safe zones та адаптивна позиція;
- 08-VIDEO-STUDIO/CUT-TRANSITION-LIBRARY.md — склейки, камера, переходи та B-roll;
- 08-VIDEO-STUDIO/MOTION-GRAPHICS-LIBRARY.md — картки, скриншоти, callouts, 3D, схеми та анімація;
- 08-VIDEO-STUDIO/SOUND-DESIGN-LIBRARY.md — запропоновані SFX, правила міксу та аудіоієрархія;
- 08-VIDEO-STUDIO/templates/EDITING-BLUEPRINT-TEMPLATE.md — структурований внутрішній план монтажу, тексту, графіки й звуку;
- 08-VIDEO-STUDIO/VIDEO-STUDIO-QUALITY-CHECKLIST.md — перевірки перед доставкою.

Усі бібліотеки — інструкції та можливі прийоми, а не наказ застосовувати кожен ефект. Обирай тільки те, що відповідає відео, вихідним матеріалам і погодженому стилю. Safe-zone виміри — робочі орієнтири, а не гарантія однакового UI на всіх пристроях; перевіряй фактичне прев'ю, якщо доступне.

## Результат і storage

- Фінальний ролик повертається в чат як файл/відеовкладення, не як Drive URL.
- Разом із MP4 поверни чотириколонковий План графіки та окремий Sound Design Plan.
- Не створюй output folder у Google Drive і не завантажуй готові ролики на Drive.
- Джерело, проміжні файли й render зберігай тільки в захищеному тимчасовому backend storage.
- Після успішної доставки очищуй тимчасові файли відповідно до retention policy.
- Якщо доставка не вдалася, збережи job на обмежений TTL для повторної спроби.
- GitHub містить код, документацію, схеми й нейтральні пресети, але не приватні відео чи готові Reels. Не додавай користувацькі ZIP/MP4 із референсами до репозиторію; зберігай лише текстовий каталог спостережень.

## Style/effects library

Зберігай окремі затверджені пресети: base editing style, captions, highlight effects, transitions, camera movement, sound design, pacing та format-specific variants. Перед глобальною зміною покажи diff і отримай підтвердження. One-off override не змінює глобальний preset.

Канонічний build prompt: `04-REEL-AI-STUDIO/01_Master_Prompt/REEL_AI_STUDIO_Claude_GitHub_Chat_Build_Prompt_v12.md`. v11 і v10 збережено як попередні версії. Використовуй v12 разом із цим Skill.

Використовуй ANIMATION-LOGIC-PROMPT.pdf та motion-effects-pack.tsx як джерела логіки/прикладів. Перевіряй сумісність коду; не вважай TSX готовим production-модулем без інтеграції та тестів.

## Job status, revisions та QA

Показуй українські статуси: очікує підтвердження монтажу, завантаження, аналіз, транскрипція, очікує погодження субтитрів, субтитри погоджено / без субтитрів погоджено, Edit Plan, План графіки, Sound Design Plan, рендер, QC, готово — MP4, План графіки й Sound Design Plan надіслано, помилка/повторна спроба. Рендер недоступний, доки немає чинного погодження субтитрів або явного рішення працювати без них. Асинхронне завершення job не дорівнює завершенню виклику інструмента.

Користувач може попросити правки в тому самому чаті. Перетвори їх на валідовані зміни поточного edit plan, перерендерюй і поверни нове MP4 attachment у цей же чат. Не кажи, що правка виконана, доки рендер і доставка не завершені.

Перевір, що до рендера отримано явне погодження субтитрів або рішення не додавати їх; що фінальні субтитри точно відповідають погодженій версії; що таймкоди й переноси рядків правильні; що План графіки відповідає фактичному відео, містить час появи/зникнення кожного елемента та не має накладок; що Sound Design Plan відповідає фактичним SFX та аудіодоріжці; перевір тривалість, синхронізацію, safe zones, накладки на обличчя/UI, чорні кадри, audio clipping, домінування голосу, відсутність нової музики без запиту, гучність SFX, формат кадру й відтворення MP4. Якщо конкретна перевірка не виконувалася, познач її NOT RUN. Якщо renderer або host delivery недоступні, підготуй edit plan, повідом про blocker і не заявляй, що ролик змонтований.

## Proof of concept before build

Перед повною реалізацією перевір: custom MCP/tools, доступ до приватного Drive, async processing, proactive request у чинний чат, повернення MP4 як attachment, редагування другої версії та cleanup. Зафіксуй реальні host limitations, size/duration limits, latency й costs. Не будуй окремий UI як обхідний шлях без згоди користувача.


## Video Editing Toolkit V1 — execution rules

The executable V1 toolkit is in `VIDEO-EDITING-TOOLKIT/`. Read its README before using it. It is a small FFmpeg-based editing toolset, not a separate app or full nonlinear editor.

- **Runtime:** execute only inside a supported Anthropic-hosted Claude Code cloud session connected to this repository. Never ask the user to install or run FFmpeg, Python packages, scripts or models on their Mac. Do not process private user videos in GitHub Actions.
- **Cloud setup:** on a fresh supported cloud session, run `bash VIDEO-EDITING-TOOLKIT/scripts/setup_cloud_environment.sh`. This installs FFmpeg/FFprobe, Python dependencies, faster-whisper and Great Vibes in the cloud VM. If package/model/font downloads or system installation are blocked, report the exact blocker. Do not say the environment is ready until setup and smoke tests succeed.
- **Private input:** Google Drive remains the approved source. Only process a source after it is securely available in the active cloud session through an authorised Drive/file-transfer mechanism. V1 does not implement Drive OAuth, folder watching or automatic polling. Never ask the user to make a private video public. Never commit source or output media to GitHub. Keep all job files inside the ignored `VIDEO-EDITING-TOOLKIT/job/` directory.
- **Inspect/transcribe:** use `video_toolkit.py inspect` and `video_toolkit.py transcribe`. faster-whisper returns a machine-generated transcript with detected language, segment and word timestamps. It is a draft only; inspect the content and prepare the complete user-facing transcript/subtitle version in chat.
- **Subtitle approval:** show the full transcript and proposed caption segmentation, preserve the original spoken language and wording, and wait for explicit approval or explicit no-subtitles choice. Only then call the `approve` command with `--confirm-user-approval`. The command saves SHA-256 hashes for the source file and exact subtitle JSON. The renderer refuses to run without a matching approval record. Any subtitle/source change requires a new approval.
- **Smart Cut:** for recordings with repeated takes, failed starts or long pauses run `smart-cut` → `continuity-check` → user review of every NEEDS REVIEW item → `apply-cuts --confirm-user-approval` before drafting subtitles. `apply-cuts` writes the cuts plus a SHA-256 lock of the decision file into the edit plan; the renderer refuses if the decisions change afterwards. Rules: `08-VIDEO-STUDIO/SMART-CUT-BEST-TAKE-ENGINE.md`.
- **Edit plan:** create `VIDEO-EDITING-TOOLKIT/job/edit-plan.json` only after subtitle approval. V1 supports clean cuts, restrained punch-in zooms (1.00–1.25), basic timed title overlays, styled captions and optional SFX. Cuts must be selected inside genuine pauses. The renderer detects caption/cut overlap; `smart-cut` verifies pause cuts against FFmpeg silence detection, but manually added cuts are not acoustically verified.
- **Render/QC:** run `render`, then `validate`. The automated validator checks streams, vertical 1080×1920, H.264/AAC, duration and non-empty output. Manually inspect the final MP4 as well; technical PASS is not a visual-quality guarantee. Do not claim checks that were not performed.
- **Deliver:** the final file path is `VIDEO-EDITING-TOOLKIT/dist/final.mp4`. Attach this actual MP4 to the **same Claude Code chat** where the user requested the edit, together with the exact four-column Graphic Plan and separate Sound Design Plan. A GitHub Actions artifact, GitHub link or Drive URL is not accepted as delivery. If the current Claude Code host cannot attach the file in the same chat, say delivery is blocked and do not claim the job is complete.
- **CI:** `.github/workflows/video-toolkit-tests.yml` is for unit tests and synthetic generated test videos only. Never pass private source videos, personal footage, credentials or finished Reels to GitHub Actions.
- **V1 limits:** no automatic Drive integration, proactive notifications, B-roll search, generated 3D scenes, complex masks/rotoscoping, face tracking, Remotion scenes or automatic music selection. Do not describe these as implemented. No new background music unless explicitly requested. Use only user-provided or properly licensed SFX recorded in `VIDEO-EDITING-TOOLKIT/ASSET-LICENSES.md`.


## Advanced Reel Motion Effects Engine

Integrate the MIT-licensed upstream project `ravexcode/claude-reel-motion-effects-skill` (https://github.com/ravexcode/claude-reel-motion-effects-skill) as an optional backend separate from the current FFmpeg Toolkit V1. Preserve its LICENSE and copyright notice when copying/adapting code; document source version, modifications and dependency/model licences.

The upstream skill supplies 17 effect template IDs: `orbit`, `couch-wall`, `ui-world`, `frame-break`, `digital-zoom`, `phone-mockup`, `checklist`, `headline-wall`, `zoom-through-cut`, `chart-grow`, `pull-back-reveal`, `green-screen`, `paper-cut`, `doodle-boil`, `vertigo`, `cover-story`, `glass-type`. Read upstream `references/effects.md` before using each template and honor its params and matte requirements. Use actual screenshots/assets only when supplied; never fabricate evidence, customer comments, results or product interfaces.

### Chat command aliases to implement
- `/motion-effects check` — dependency/model checks with PASS/FAIL/NOT RUN.
- `/motion-effects list` — list all effects with matte requirement, suitable use and real implementation status.
- `/motion-effects preview <video> --effect <id> --at "<word or phrase>" [--duration 3]` — render a short example from the user's footage.
- `/motion-effects preview-all <video>` — render a batch preview of all 17 effects using one suitable trigger/segment per effect and create a labelled comparison contact sheet/reel.
- `/motion-effects compare <video> --effects orbit,paper-cut,glass-type --at "<phrase>"` — compare selected effects on the same source segment.
- `/motion-effects auto <video>` — analyse transcript/visuals, propose suitable effects and trigger times; wait for plan approval.
- `/motion-effects apply <video> --effect <id> --at "<word or phrase>"` — add an approved scene and re-render full video.
- `/motion-effects revise <scene-id> <instruction>` and `/motion-effects remove <scene-id>` — revise/remove one scene and reassemble.
- `/motion-effects export-contact-sheet <job-id>` — return a labelled sheet if the chat host supports image attachments.

### CLI wrappers (implementation targets only)
Implement and test these wrappers before claiming they are runnable:
`python VIDEO-EDITING-TOOLKIT/scripts/motion_effects.py check`
`python VIDEO-EDITING-TOOLKIT/scripts/motion_effects.py list`
`python VIDEO-EDITING-TOOLKIT/scripts/motion_effects.py preview --input <private-video> --effect <id> --at "<phrase>" --duration 3`
`python VIDEO-EDITING-TOOLKIT/scripts/motion_effects.py preview-all --input <private-video>`
`python VIDEO-EDITING-TOOLKIT/scripts/motion_effects.py compare --input <private-video> --effects orbit,paper-cut,glass-type --at "<phrase>"`
`python VIDEO-EDITING-TOOLKIT/scripts/motion_effects.py apply --input <private-video> --effect <id> --at "<phrase>"`

### Required execution workflow
1. Work only on a private source video securely present in the current job workspace. Never commit source footage, extracted frames, mattes, contact sheets or rendered videos to Git.
2. Inspect metadata and generate word-level transcript timestamps in the actual spoken language.
3. Enforce the existing exact subtitle approval/no-subtitles gate before any preview render, contact sheet or final render.
4. Analyse script, spoken words, gestures, assets and composition. Propose trigger word/time, effect, what appears, duration and rationale; obtain explicit effect-plan approval.
5. Generate one matte only if approved effects require it. Inspect matte edges, holes, flicker and silhouette before use.
6. Prepare each scene using the upstream template, documented params and scene-local word timings. Render via the upstream headless Chrome engine and create a contact sheet.
7. Review face visibility, word alignment, safe zones, text legibility, clipping, matte artefacts and scene rhythm. Iterate only affected scenes.
8. Assemble approved scenes over original footage, preserve original audio, perform full QC and deliver MP4 plus four-column Graphic Plan and separate Sound Design Plan in the same chat where host file attachments are supported.
9. Keep intermediates under ignored temporary job storage and clean them under the retention policy after confirmed delivery.

Upstream runtime requirements: Python 3.9+, FFmpeg, Node 18+, Chrome/Chromium via Playwright, faster-whisper; matte scenes additionally use onnxruntime, numpy and opencv-python-headless. Install in an isolated pinned environment, run the upstream doctor script and verify model downloads. Do not assert setup is complete until checks pass.

Timing and design: trigger 2–3 frames before a spoken word where appropriate; entrance 0.2–0.35 s, readable hold, clean exit; one main idea at a time; no identical heavy effect back-to-back; at least 1.5 s plain talking between heavy effects unless plan justifies otherwise; conservative top 220 px, bottom 380 px, right 140 px reserves; foreground graphics never obscure the face; behind-speaker graphics require a clean matte. Scene animation must be deterministic as a function of frame/time.

Track effect statuses independently: SPECIFIED, TEMPLATE_IMPORTED, RENDERABLE, QC_PASSED, PRODUCTION_READY. Never mark an effect implemented because documentation was added. Keep current FFmpeg Toolkit V1 intact; prove one matte-free scene (checklist) and one matte scene (paper-cut) before expanding.
