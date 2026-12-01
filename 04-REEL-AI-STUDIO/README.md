# REEL AI STUDIO

REEL AI STUDIO — чат-агент для автоматичного монтажу готових Reels. Користувач керує процесом у чаті; відео обробляється у хмарному backend і повертається як MP4 attachment у цей самий чат.

## Єдина активна специфікація

- 01_Master_Prompt/REEL_AI_STUDIO_Claude_GitHub_Chat_Build_Prompt_v12.md — єдиний актуальний build master prompt (v11 і v10 збережено як попередні версії).
- ../08-VIDEO-STUDIO/VIDEO-EDITING-REFERENCE-LIBRARY.md — 16 рівноцінних візуальних референсів і монтажні архетипи.
- ../08-VIDEO-STUDIO/TEXT-AND-SUBTITLE-SYSTEM.md — текст, субтитри й safe zones.
- ../08-VIDEO-STUDIO/CUT-TRANSITION-LIBRARY.md — склейки, переходи та камера.
- ../08-VIDEO-STUDIO/MOTION-GRAPHICS-LIBRARY.md — motion graphics.
- ../08-VIDEO-STUDIO/SOUND-DESIGN-LIBRARY.md — SFX та аудіоплан.
- ../08-VIDEO-STUDIO/templates/EDITING-BLUEPRINT-TEMPLATE.md — шаблон production plan.
- ../08-VIDEO-STUDIO/VIDEO-STUDIO-QUALITY-CHECKLIST.md — контроль якості.
- 02_Animation_and_Motion/ANIMATION-LOGIC-PROMPT.pdf — джерело правил анімації.
- 02_Animation_and_Motion/motion-effects-pack.tsx — кодовий пакет ефектів для перевірки/інтеграції; не production-плагін без тестів.

Google Drive — лише джерело вхідних відео. Після стартового підтвердження Claude показує повний текст субтитрів із таймкодами; користувач виправляє та явно погоджує конкретну версію або явно обирає роботу без субтитрів. Лише після цього backend може запускати рендер.

## Результат кожного ролика

1. **MP4** — готове відео як attachment у тому самому чаті.
2. **План графіки** — обов'язкова таблиця рівно з чотирма колонками: # | Час | Субтитри (золотим = виділено голосом, курсивом = Great Vibes) | Камера / ефект.
3. **Sound Design Plan** — окрема таймкодована таблиця звукових подій та приміток щодо міксу.

Graphic Plan не отримує п'ятої колонки для звуку. У «Камера / ефект» описуються плани камери, переходи, B-roll, картки, скриншоти, анімації та всі інші візуальні події.

## Editing direction

П'ять монтажних архетипів: Talking Head + Kinetic Captions; Talking Head + Floating Graphics; Presenter + Motion Graphics; Talking Head + B-roll Storytelling; Full-screen Visual Inserts. Вони можуть поєднуватися. Усі 16 наданих відео — рівноцінні референси, а не один шаблон.

Помітна візуальна зміна приблизно кожні 3–4 секунди — орієнтир ритму, а не вимога додавати перехід через однакові інтервали. Safe-zone значення є внутрішніми орієнтирами; перевіряй фактичне прев'ю.

## Audio

Голос завжди залишається на першому місці. Оригінальна аудіодоріжка зберігається, якщо не запитано інше. **Нова фонова музика не додається без прямого прохання користувача.** SFX використовуються вибірково та синхронно з візуальними подіями. Не вигадуй, що конкретний звук було почуто в референсі без прямого аудіоаналізу.

Фінальні відео не зберігаються в Google Drive. Proactive notification у відкритий чат і MP4 attachment delivery мають пройти proof of concept у конкретному host/connector; не симулюй ці можливості, якщо host їх не підтримує.

Out of scope: standalone web editor, user dashboard, end-user timeline/preview UI, зберігання фінальних Reels у Google Drive.
