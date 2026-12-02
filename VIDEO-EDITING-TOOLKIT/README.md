# Video Editing Toolkit — V1

Невеликий FFmpeg-based набір інструментів для монтажу Reels у **Claude Code cloud sessions**. GitHub зберігає код, налаштування, схеми й тести. Монтаж виконується у віддаленій хмарній сесії Claude Code, а не на Mac користувача й не в окремому застосунку.

## Що входить у V1

- Перевірка технічних параметрів відео через ffprobe.
- Розпізнавання мовлення через multilingual faster-whisper із таймкодами сегментів і слів.
- Обов'язкове явне погодження субтитрів перед будь-яким рендером. Погодження прив'язується до SHA-256 вихідного відео та точного JSON субтитрів.
- Субтитри ASS: білий текст, золоті голосові наголоси (#FFC95C), Great Vibes для фрагментів, які позначені курсивом у погодженому Плані графіки.
- Smart Cut & Best Take Engine: пошук повторених дублів і невдалих стартів у транскрипті, технічна попередня оцінка дублів, FFmpeg-детекція тиші (поріг −38 dBFS або auto), скорочення довгих пауз зі збереженням room tone, пари кадрів для перевірки склейок, Human Review Mode і блокування рендера до погодження рішень. Див. [08-VIDEO-STUDIO/SMART-CUT-BEST-TAKE-ENGINE.md](../08-VIDEO-STUDIO/SMART-CUT-BEST-TAKE-ENGINE.md).
- Вирізання визначених фрагментів, помірні punch-in zoom 1.00–1.25, прості текстові заголовки; мікрофейди аудіо 10 мс на склейках проти клацань.
- Додавання лише явно запланованих SFX з наданих або ліцензованих аудіофайлів.
- Експорт вертикального MP4 1080×1920, H.264/AAC та базова технічна перевірка.

V1 навмисно є простим монтажним інструментом, а не повноцінним нелінійним відеоредактором. Він не генерує B-roll, складні 3D-сцени, автоматичне відстеження облич, складні маски/ротоскопіювання чи довільні ефекти з референсів. Складні motion graphics залишаються наступним етапом після перевірки простого циклу.

## Середовище виконання

Запускай Toolkit лише в підтримуваній **Anthropic-hosted Claude Code cloud session**, підключеній до цього GitHub-репозиторію. Не проси користувача встановлювати FFmpeg або запускати скрипти на своєму Mac.

Початкове налаштування в новій хмарній сесії:

    bash VIDEO-EDITING-TOOLKIT/scripts/setup_cloud_environment.sh

Скрипт встановлює FFmpeg/FFprobe, системні шрифти, Python virtual environment, faster-whisper та Great Vibes у хмарному середовищі. Модель faster-whisper завантажується під час першої транскрипції. Для встановлення потрібен доступ до пакетних і model/font host. Якщо середовище не дозволяє встановлення або завантаження, повідом точний blocker; не заявляй, що середовище готове.

## Вхідне відео й доставка результату

Затверджений напрямок продукту: Google Drive — лише джерело вихідного відео; готовий MP4 повертається **в той самий чат Claude Code**, де користувач дав завдання.

Toolkit приймає приватний файл після того, як авторизований Drive connector або підтримуваний файловий механізм безпечно зробив його доступним у поточній хмарній сесії. V1 ще не реалізує Drive OAuth, watcher або автоматичне опитування папки. Не проси зробити приватне відео публічним. Не додавай відео до GitHub.

Після рендерингу та успішної перевірки Claude Code має прикріпити файл VIDEO-EDITING-TOOLKIT/dist/final.mp4 безпосередньо в цей самий чат, використовуючи підтримуваний host file-transfer механізм. GitHub Actions artifact, посилання на Google Drive або зовнішній URL не є заміною такої доставки. Доступність вкладень потрібно перевірити в реальному акаунті/host користувача. Якщо Claude Code не може повернути MP4 attachment у цей чат, повідом, що доставка заблокована, і не заявляй про завершення.

## Робочий процес

1. Отримай відеофайл з авторизованого Google Drive input через підтримуваний connector/file transfer. Зберігай його поза Git, наприклад у тимчасовій папці VIDEO-EDITING-TOOLKIT/job/source.mp4.
2. Перевір відео:

    VIDEO-EDITING-TOOLKIT/.venv/bin/python VIDEO-EDITING-TOOLKIT/scripts/video_toolkit.py inspect --input VIDEO-EDITING-TOOLKIT/job/source.mp4 --output VIDEO-EDITING-TOOLKIT/job/video-metadata.json

3. Створи транскрипцію:

    VIDEO-EDITING-TOOLKIT/.venv/bin/python VIDEO-EDITING-TOOLKIT/scripts/video_toolkit.py transcribe --input VIDEO-EDITING-TOOLKIT/job/source.mp4 --output VIDEO-EDITING-TOOLKIT/job/transcript.json --model small

   За потреби можна задати мову явно через --language en, --language uk або --language pl. За замовчуванням мова визначається автоматично. Це машинна чернетка, не підтверджений текст.

3a. Smart Cut (якщо в записі є дублі, невдалі старти або довгі паузи):

    VIDEO-EDITING-TOOLKIT/.venv/bin/python VIDEO-EDITING-TOOLKIT/scripts/video_toolkit.py smart-cut --input VIDEO-EDITING-TOOLKIT/job/source.mp4 --transcript VIDEO-EDITING-TOOLKIT/job/transcript.json --output VIDEO-EDITING-TOOLKIT/job/smart-cut.json --report VIDEO-EDITING-TOOLKIT/job/smart-cut-report.md --noise-db auto
    VIDEO-EDITING-TOOLKIT/.venv/bin/python VIDEO-EDITING-TOOLKIT/scripts/video_toolkit.py continuity-check --input VIDEO-EDITING-TOOLKIT/job/source.mp4 --decisions VIDEO-EDITING-TOOLKIT/job/smart-cut.json --frames-dir VIDEO-EDITING-TOOLKIT/job/continuity --output VIDEO-EDITING-TOOLKIT/job/continuity.json

   Переглянь кадри, постав фінальні оцінки дублям, покажи звіт користувачу й вирішіть усі NEEDS REVIEW. Після явного погодження:

    VIDEO-EDITING-TOOLKIT/.venv/bin/python VIDEO-EDITING-TOOLKIT/scripts/video_toolkit.py apply-cuts --input VIDEO-EDITING-TOOLKIT/job/source.mp4 --decisions VIDEO-EDITING-TOOLKIT/job/smart-cut.json --plan-out VIDEO-EDITING-TOOLKIT/job/edit-plan.json --kept-transcript VIDEO-EDITING-TOOLKIT/job/kept-transcript.json --report VIDEO-EDITING-TOOLKIT/job/smart-cut-final.md --confirm-user-approval

   Субтитри далі готуй з kept-transcript.json. На кроці 6 доповнюй цей edit-plan.json (zoom, titles, SFX), не змінюючи cuts і smart_cut; якщо вирізки треба змінити — редагуй рішення і запускай apply-cuts повторно.

4. Підготуй повний текст субтитрів із таймкодами з транскрипції та покажи його користувачеві в чаті. Не перекладай, не переписуй і не покращуй слова спікера. Сумнівні місця позначай у квадратних дужках. Дочекайся явного погодження саме цієї версії або явного рішення не додавати субтитри.

   Формат approved_subtitles.json:

    {
      "version": 1,
      "language": "en",
      "segments": [
        {
          "start": 0.8,
          "end": 2.6,
          "parts": [
            {"text": "The first phrase ", "style": "normal"},
            {"text": "with vocal emphasis", "style": "gold"}
          ]
        }
      ]
    }

   Стилі: normal, gold, script, gold_script. Використовуй script лише для фрагментів, які в погодженому Плані графіки явно мають бути набрані Great Vibes. Звичайні субтитри не перетворюй автоматично на курсив.

5. Зафіксуй рішення тільки після явного погодження в чаті:

    VIDEO-EDITING-TOOLKIT/.venv/bin/python VIDEO-EDITING-TOOLKIT/scripts/video_toolkit.py approve --source VIDEO-EDITING-TOOLKIT/job/source.mp4 --subtitles VIDEO-EDITING-TOOLKIT/job/approved_subtitles.json --approval VIDEO-EDITING-TOOLKIT/job/subtitle-approval.json --confirm-user-approval

   Якщо користувач явно обирає відео без субтитрів, використовуй --no-subtitles замість --subtitles. Не вважай мовчання або початкову згоду на монтаж погодженням субтитрів.

6. Склади VIDEO-EDITING-TOOLKIT/job/edit-plan.json. Таймкоди cuts і zoom_events задаються відносно вихідного відео; titles і SFX — відносно фінальної монтажної шкали часу:

    {
      "version": 1,
      "fps": 30,
      "cuts": [{"start": 8.2, "end": 8.8}],
      "zoom_events": [{"start": 12.0, "end": 15.0, "zoom": 1.08}],
      "titles": [{"start": 0.4, "end": 2.5, "text": "A short hook", "position": "top"}],
      "sfx": [{"path": "VIDEO-EDITING-TOOLKIT/assets/sound-effects/whoosh.wav", "at": 2.4, "volume": 0.16}]
    }

   Cuts мають бути обрані у справжніх паузах і не повинні перетинати погоджений сегмент субтитрів. Renderer перевіряє конфлікт із сегментами субтитрів. Вирізки пауз, створені smart-cut, перевірені FFmpeg-детектором тиші; вирізки, додані вручну, акустично не перевіряються — Claude повинен перевірити аудіо, перш ніж їх планувати. Zoom обмежений 1.00–1.25. Час titles і SFX вказується за фінальною монтажною шкалою. SFX має бути наданий користувачем або належно ліцензований та внесений до ASSET-LICENSES.md. Порожній масив sfx — нормальний варіант.

7. Запусти рендер та перевір MP4:

    VIDEO-EDITING-TOOLKIT/.venv/bin/python VIDEO-EDITING-TOOLKIT/scripts/video_toolkit.py render --input VIDEO-EDITING-TOOLKIT/job/source.mp4 --plan VIDEO-EDITING-TOOLKIT/job/edit-plan.json --subtitles VIDEO-EDITING-TOOLKIT/job/approved_subtitles.json --approval VIDEO-EDITING-TOOLKIT/job/subtitle-approval.json --output VIDEO-EDITING-TOOLKIT/dist/final.mp4
    VIDEO-EDITING-TOOLKIT/.venv/bin/python VIDEO-EDITING-TOOLKIT/scripts/video_toolkit.py validate --input VIDEO-EDITING-TOOLKIT/dist/final.mp4 --output VIDEO-EDITING-TOOLKIT/dist/qc-report.json

   Для погодженого варіанта без субтитрів пропусти параметр --subtitles під час рендера. Не доставляй відео, якщо технічна перевірка не пройшла. Ручний перегляд MP4 також обов'язковий: автоматичний PASS не доводить естетичну якість, точність усіх таймкодів або відсутність візуальних артефактів.

8. Поверни VIDEO-EDITING-TOOLKIT/dist/final.mp4 як вкладення в цей самий чат Claude Code разом із точною чотириколонковою таблицею Плану графіки та окремим Sound Design Plan. Не використовуй GitHub Actions artifacts чи Drive як місце доставки готового ролика.

## Hard Render Lock

Команда approve записує SHA-256 вихідного відео та точного JSON субтитрів. Команда render відмовляється працювати без статусу SUBTITLES_APPROVED або NO_SUBTITLES_APPROVED та збігу обох хешів. Зміна вихідного відео або погодженого JSON вимагає повторного погодження.

Це захист від випадкового запуску рендера без актуального погодження у межах job workspace, а не незламний security boundary проти людини, яка може редагувати файли workspace. Claude також зобов'язаний дотримуватися правил погодження в чаті.

## GitHub Actions

.github/workflows/video-toolkit-tests.yml запускає тільки unit tests і синтетичний smoke test на штучно створених тестових відео. Workflow не повинен отримувати, зберігати або монтувати приватні відео користувача. Реальний монтаж відбувається в поточній Claude Code cloud session, щоб готовий MP4 можна було повернути в той самий чат.

## Межі V1

- Є: inspect, multilingual transcript draft with word timestamps, Smart Cut take/silence analysis with Human Review and decision lock, explicit subtitle approval lock, clean cuts, restrained punch-in zoom, basic title overlays, styled subtitles, optional SFX, vertical MP4 export and technical validation.
- Немає: автоматичного Google Drive OAuth/watcher, proactive notifications, гарантованої автоматичної доставки attachment без перевірки host, пошуку B-roll, складних 3D/Remotion-сцен, складних масок/ротоскопіювання, автоматичного face tracking або автоматичного вибору музики.
- faster-whisper створює машинну чернетку; користувач має перевірити повний текст і погодити його.
- Smart Cut не оцінює автоматично міміку, жести, енергію чи інтонацію: це робить Claude за кадрами з continuity-check, а остаточне рішення за користувачем. Відеокросфейди та автоматичне маскування jump cut не реалізовані.
- Статус READY дозволений лише після запуску тестів, перевірки реального cloud environment та підтвердження доставки файлу як вкладення в той самий чат. Невиконані перевірки позначай NOT RUN.
