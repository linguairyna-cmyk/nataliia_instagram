# AI LAB

AI LAB — простір, де викладачі, експерти й автори освітніх продуктів можуть використовувати AI для роботи, творчості та розвитку своїх проєктів.

Тут можна не лише отримувати відповіді, а й створювати повноцінні продукти: від ідеї та концепції до першого редагованого прототипу, готових матеріалів або реалізації. Репозиторій містить Claude Code Skills, workflow, промпти, шаблони й вихідні матеріали. Не кожна папка є готовим застосунком.

## Як почати

1. Спершу відкрий `00-START-HERE/REPOSITORY_GUIDE_UA.md`, щоб зрозуміти структуру та можливості кожної папки.
2. Відкрий корінь репозиторію в Claude Code або Claude Desktop → Code.
3. Переглянь .claude/settings.json і .claude/hooks/onboarding-trigger.py, перш ніж дозволяти project hooks.
4. Почни нову сесію й напиши **«Привіт»**.
5. Якщо особистий профіль ще не налаштований, AI LAB покаже привітання та запустить /onboarding із запитаннями по одному.
6. Після налаштування профілю можна писати природною мовою: «контент», «карусель», «відео», «сайт», «застосунок» або «меню».

Якщо автоматичний hook не підтримується поточним режимом, введи /onboarding вручну або скористайся інструкцією з 00-START-HERE/START_CLAUDE_CODE_UA.md.

## Основні можливості

| Напрямок | Для чого |
|---|---|
| Instagram та контент | Стратегія, контент-плани, дописи, Reels, Stories і маркетингові матеріали |
| Каруселі та дизайн | Концепції, структура слайдів, тексти й дизайн-специфікації |
| Instagram Visual Grid | Планування 3-колонкової сітки, обкладинок, кольорового ритму та візуального preview профілю |
| Відео | Монтаж, погодження субтитрів до рендера, План графіки «По секундах», animation logic і motion effects |
| Застосунки | Проєктування навчальних застосунків, платформ і кабінетів |
| Сайти | Структура, тексти, дизайн і responsive-сайти |
| Персональний профіль | Налаштування Tone of Voice, Brand DNA та аудиторії |

## Головні команди

- /onboarding — персональне налаштування AI LAB
- /menu — головне меню
- /instagram-content — Instagram і контент (зокрема планування візуальної сітки профілю)
- /carousel-studio — створення каруселі
- /video-studio — робота з відео
- /app-builder — створення застосунку
- /website-builder — створення сайту

Не обов'язково пам'ятати команди: можна просто описати завдання звичайними словами.

## Як ми працюємо

Для великих завдань стандартний процес такий:

**коротке інтерв'ю → концепція → погодження → перший редагований артефакт або прототип → правки → погодження → фінальна реалізація та перевірки.**

Для простих і чітко сформульованих запитів можна переходити до роботи без зайвих питань. AI LAB використовує вже надану інформацію, щоб не перепитувати те саме.

## Персональні дані та передавання

- Цей репозиторій є стартовим шаблоном для учасників AI LAB. Щоб отримати копію, натисни **Code → Download ZIP**.
- Інструкція зі створення власного приватного репозиторію та завантаження файлів: `00-START-HERE/UPLOAD-TO-YOUR-GITHUB_UA.md`.
- Реальні профілі користувача зберігаються локально в `.user-profile/` і не комітяться в Git.
- `PERSONAL-PROFILES/` містить лише нейтральні порожні шаблони.
- У цьому шаблоні немає архівної папки з дубльованими матеріалами чи персонального профілю автора курсу.
- Не передавай іншим людям доступ до свого приватного робочого репозиторію, паролі, API-ключі або токени.

## Важливо

Промпт — не застосунок. Claude Code Skill — не зовнішня інтеграція. Скрипту потрібне відповідне середовище. Прототип — не production. Заявляй про реалізацію, підключення й deploy тільки після фактичної перевірки.

Усі інструкції для користувача мають бути українською. Не публікуй контент, не надсилай DM і не змінюй зовнішні акаунти без окремого дозволу.


## Якщо Claude знову питає про старий Voice Profile
Почни з власного приватного репозиторію, створеного за інструкцією `00-START-HERE/UPLOAD-TO-YOUR-GITHUB_UA.md`, і відкрий нову сесію Claude Code. AI LAB використовує для персоналізації виключно `.user-profile/`. Будь-які застарілі локальні файли поза цією папкою ігноруються, якщо користувач сам прямо не попросив їх перевірити.


## Canonical system references

- Onboarding: .claude/skills/onboarding/SKILL.md
- Instagram competitor research: `.claude/skills/competitor-research/SKILL.md`
- Primary browser setup: `00-START-HERE/CLAUDE-IN-CHROME-SETUP_UA.md`
- Optional HasData Advanced Workflow: `00-START-HERE/INSTAGRAM-MCP-SETUP_UA.md`
- Competitor Research Report template: `01-INSTAGRAM-AI-MANAGER/templates/COMPETITOR-RESEARCH-REPORT.template.md`
- Tone of Voice evidence: .claude/skills/onboarding/references/TONE-OF-VOICE-EVIDENCE-SYSTEM.md
- Instagram Research Week 01: 01-INSTAGRAM-AI-MANAGER/docs/WEEK-01-INSTAGRAM-RESEARCH.md
- Project Decision Log: PROJECTS/_TEMPLATES/PROJECT-DECISION-LOG.template.md
- Carousel Design System: 03-CAROUSEL-STUDIO/DESIGN-SYSTEM-INTEGRATION.md
- REEL AI STUDIO chat prompt: 04-REEL-AI-STUDIO/01_Master_Prompt/REEL_AI_STUDIO_Claude_GitHub_Chat_Build_Prompt_v12.md
- Programme alignment audit: 00-START-HERE/PROGRAM-ALIGNMENT-MATRIX_UA.md

Це окремий учасницький шаблон. Наявність prompt/Skill не означає, що інтеграція чи продукт уже працює: дивись acceptance tests і proof of concept.


### Instagram Visual Intelligence

The Instagram Visual Grid Planner now includes a composition method, a visual-audit rubric, upstream integration notes and an expanded grid-plan template. It can guide 3x3, 3x4 and 3x5 layouts, cover art direction, crop checks and visual-rhythm reviews. Actual preview rendering and automated crop validation must be treated as unimplemented until separately built and tested. The module does not publish or schedule posts.
