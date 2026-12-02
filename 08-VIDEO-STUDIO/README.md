# Video Studio

**Claude Code Skill:** /video-studio  
**Canonical build prompt:** [REEL AI STUDIO v12](../04-REEL-AI-STUDIO/01_Master_Prompt/REEL_AI_STUDIO_Claude_GitHub_Chat_Build_Prompt_v12.md)

Цей модуль — чатова точка входу для роботи з готовими відеофайлами. Для автоматичного монтажу використовується REEL AI STUDIO у 04-REEL-AI-STUDIO/.

## Canonical libraries

- [VIDEO-EDITING-REFERENCE-LIBRARY.md](VIDEO-EDITING-REFERENCE-LIBRARY.md) — 16 рівноцінних візуальних референсів і п'ять архетипів монтажу.
- [TEXT-AND-SUBTITLE-SYSTEM.md](TEXT-AND-SUBTITLE-SYSTEM.md) — розміщення тексту, типи субтитрів, safe zones та адаптивна композиція.
- [CUT-TRANSITION-LIBRARY.md](CUT-TRANSITION-LIBRARY.md) — склейки, камера, переходи та B-roll.
- [MOTION-GRAPHICS-LIBRARY.md](MOTION-GRAPHICS-LIBRARY.md) — картки, скриншоти, callouts, 3D, схеми та кінетична типографіка.
- [SOUND-DESIGN-LIBRARY.md](SOUND-DESIGN-LIBRARY.md) — SFX-категорії, Sound Design Plan та правила мікшування.
- [EDITING-BLUEPRINT-TEMPLATE.md](templates/EDITING-BLUEPRINT-TEMPLATE.md) — структурований план монтажу, графіки, тексту й звуку.
- [SMART-CUT-BEST-TAKE-ENGINE.md](SMART-CUT-BEST-TAKE-ENGINE.md) — вибір найкращих дублів, видалення невдалих спроб, скорочення пауз, перевірка безперервності та Human Review Mode.
- [VIDEO-STUDIO-QUALITY-CHECKLIST.md](VIDEO-STUDIO-QUALITY-CHECKLIST.md) — Visual, Audio та Technical QA.
- [VIDEO_BRIEF_TEMPLATE.md](templates/VIDEO_BRIEF_TEMPLATE.md) — бриф на окремий ролик.

## Workflow

Джерело відео → підтвердження старту монтажу → аналіз відео/аудіо → транскрипція → Smart Cut (дублі, невдалі спроби, паузи, Human Review, погодження рішень) → повний текст субтитрів із таймкодами → виправлення й явне погодження субтитрів (або явне рішення не додавати їх) → вибір монтажного архетипу → Edit Plan → чотириколонковий Graphic Plan → окремий Sound Design Plan → render → Visual/Audio/Technical QA → MP4, План графіки та Sound Design Plan у тому самому чаті.

**До погодження субтитрів рендер, preview render і частковий export заблоковані.**

## Graphic Plan — формат «По секундах»

Рівно чотири колонки:

**# | Час | Субтитри (золотим = виділено голосом, курсивом = Great Vibes) | Камера / ефект**

Кожен рядок охоплює часовий відрізок і містить повний погоджений текст. Жирний текст означає золотий голосовий акцент, курсив — Great Vibes. У «Камера / ефект» вказуються кадр, композиція, переходи, B-roll, скриншоти, текстові/графічні вставки та підтаймкоди подій.

**Не додавай звук п'ятою колонкою.** Для нього є окремий Sound Design Plan.

## Editing direction and visual rhythm

Усі 16 відео з наданої добірки — рівноцінні референси. П'ять базових архетипів:
- Talking Head + Kinetic Captions
- Talking Head + Floating Graphics
- Presenter + Motion Graphics
- Talking Head + B-roll Storytelling
- Full-screen Visual Inserts

Один ролик може поєднувати кілька архетипів. Помітна візуальна зміна приблизно кожні 3–4 секунди — орієнтир, а не механічна вимога робити перехід. Зміною може бути новий crop, графіка, B-roll, текстова подія або композиція. Довший статичний кадр дозволений за свідомої творчої причини.

## Text and safe zones

Основний формат — 1080 × 1920 px (9:16). Safe-zone числа в бібліотеці — внутрішні консервативні орієнтири, а не гарантія однакового Instagram UI. Важливий текст, обличчя, CTA, логотипи та докази тримай у Safe Content Zone; фонові фото, декор і неважливі графічні елементи можуть використовувати Visual Bleed Zone. Перевіряй фактичне прев'ю, якщо воно доступне.

## Sound policy

Голос спікера завжди головний. Оригінальне аудіо зберігається, якщо користувач не попросив змін. **Нова фонова музика не додається без прямого прохання.** SFX використовуються вибірково, синхронно з візуальною подією й не повинні маскувати голос. Якщо звукові ефекти не потрібні, так і зазначай.

Google Drive використовується лише для вхідних відео. Готові ролики в Drive не зберігаються. Окремий user-facing editor, preview UI або timeline не створюються.

Proactive notification у вже відкритий Claude chat та повернення MP4 як attachment потребують підтвердження підтримки конкретним host/connector. До proof of concept не обіцяй ці можливості як уже доступні.

**Статус реалізації:** ці бібліотеки та правила є документацією/специфікацією. Автоматична обробка safe zones, SFX та seamless-перевірка не вважаються production-реалізованими, доки не пройдуть відповідні інтеграційні тести.


## Executable Video Editing Toolkit V1

[Open Video Editing Toolkit V1](../VIDEO-EDITING-TOOLKIT/README.md).

The Toolkit provides the first small executable FFmpeg workflow: metadata inspection, multilingual speech-to-text draft, explicit hash-bound subtitle approval, clean cuts, restrained punch-in zoom, basic title overlays, styled subtitles, optional licensed SFX, vertical MP4 render and technical validation.

- Runtime: supported Anthropic-hosted Claude Code cloud session; no local Mac setup.
- Input: Google Drive remains input-only. V1 does not yet include Drive OAuth or folder watching; the source must be securely available in the active cloud session.
- Output: the final MP4 must be attached in the same Claude Code chat as the original request, alongside the Graphic Plan and separate Sound Design Plan.
- GitHub Actions: synthetic tests only; private user videos must never enter CI.
- Limits: no B-roll search, complex 3D/Remotion scenes, face tracking, advanced masking or automatic music selection.

The repository CI tests have passed for the current Toolkit commit. The real Claude Code cloud setup, authorised Drive transfer and same-chat MP4 attachment delivery still require a test in the user's actual Claude Code host before this workflow can be called operational.


## Advanced Motion Effects Engine

An optional 17-effect talking-head scene engine based on [ravexcode/claude-reel-motion-effects-skill](https://github.com/ravexcode/claude-reel-motion-effects-skill) (MIT) is specified separately from the current FFmpeg Toolkit V1.

- [MOTION-EFFECTS-ENGINE-INTEGRATION.md](MOTION-EFFECTS-ENGINE-INTEGRATION.md) — effect catalogue, matte requirements, chat commands, target CLI wrappers, runtime, pipeline, approvals, privacy and implementation status.
- [MOTION-GRAPHICS-LIBRARY.md](MOTION-GRAPHICS-LIBRARY.md) — consolidated visual-motion library.

The goal is to preview one effect, compare selected effects on the same source moment, or generate a labelled comparison sheet/reel of all 17 effects from the user's actual video. These are implementation targets until engine integration and real renders pass QA. The existing FFmpeg Toolkit V1 does not yet render these advanced effects.
