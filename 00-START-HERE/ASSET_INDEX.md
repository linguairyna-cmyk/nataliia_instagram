# Asset Index — AI LAB

Це актуальна карта репозиторію. Активні Skills мають одну канонічну копію в .claude/skills/. Для повного опису всіх папок, їхніх функцій і можливостей дивись [REPOSITORY_GUIDE_UA.md](REPOSITORY_GUIDE_UA.md).

## 01 — Instagram AI Manager
Документи для розробки Instagram-маркетингової системи:
- 01-INSTAGRAM-AI-MANAGER/documents/Instagram_AI_Manager_Prompts_UA.docx
- 01-INSTAGRAM-AI-MANAGER/documents/Instagram_AI_Manager_Roadmap_UA.docx
- 01-INSTAGRAM-AI-MANAGER/documents/Instagram_AI_Manager_How_To_UA.docx

## 02 — Internal Instagram Skills
Внутрішній набір спеціалізованих Instagram Skills:
.claude/skills/ig-*/

Команди, допоміжні файли, інструкція, атрибуція та MIT License:
- 02-INSTAGRAM-AGENT/INSTALLED_SKILLS.md
- 02-INSTAGRAM-AGENT/SOURCE_PROVENANCE.md
- 02-INSTAGRAM-AGENT/upstream/

Ці інструменти є частиною внутрішньої архітектури AI LAB. Їхні технічні назви та список команд не потрібно показувати у вітальному повідомленні чи користувацькому меню. Маршрутизація відбувається за змістом запиту.

Дублікати старого набору з початкового ZIP прибрані з активної структури. Оригінальний розпакований snapshot збережений у COURSE_AI_ASSETS_01-03/ як архів для звірки; не використовуй його для повсякденної роботи. Активні матеріали розміщені у впорядкованих модулях. Архів виключений зі shareable export.

## 03 — Carousel Studio
- Master prompt: 03-CAROUSEL-STUDIO/CAROUSEL_STUDIO_MASTER_PROMPT_UA_v2.md
- Канонічний Skill: .claude/skills/carousel-studio/SKILL.md

## 04 — REEL AI STUDIO
- Build Master Prompt v9: 04-REEL-AI-STUDIO/01_Master_Prompt/REEL_AI_STUDIO_Claude_GitHub_Build_Prompt_v9.md
- Animation Logic: 04-REEL-AI-STUDIO/02_Animation_and_Motion/ANIMATION-LOGIC-PROMPT.pdf
- Motion Effects Pack: 04-REEL-AI-STUDIO/02_Animation_and_Motion/motion-effects-pack.tsx

TSX — вихідний код 12 Remotion overlay effects, не готовий standalone-плагін. Перевір версії, типи, залежності та рендер перед інтеграцією.

## 05 — Teacher App Builder
Skill /app-builder. Інтерв'ю → продуктова специфікація → редагований UI-прототип → погодження → production-код, Supabase, Netlify, Telegram bot/Mini App за потреби.
Шаблони: 05-TEACHER-APP-BUILDER/templates/.

## 06 — Website Builder
Skill /website-builder. Інтерв'ю → sitemap/content/design/SEO → редагований прототип → погодження → responsive website, Netlify package та інструкція.
Шаблони: 06-WEBSITE-BUILDER/templates/.

## 07 — Instagram Content Studio
Skill /instagram-content. Інтерв'ю → кут подачі → погодження → контент → редактура.
Шаблони: 07-INSTAGRAM-CONTENT-STUDIO/templates/.

## 08 — Video Studio
Skill /video-studio. Монтажний бриф → перевірка матеріалів → edit plan/timeline → погодження → реалізація/рендер, якщо середовище підтримує.
Шаблони: 08-VIDEO-STUDIO/templates/.

## 09 — System Menu
Skill /menu. Природна маршрутизація до потрібних модулів без необхідності запам'ятовувати назви команд.

## Personal Profiles and Projects
- /onboarding створює профілі локально в .user-profile/.
- PERSONAL-PROFILES/ містить порожні шаблони.
- PROJECTS/ містить файли індивідуальних проєктів.
- .user-profile/ ігнорується Git і виключена з shareable ZIP.

## Відомі обмеження
- Початковий REEL_AI_STUDIO_STARTER.zip version 8 не був доступний у вихідному архіві; не підміняй його іншою збіркою.
- Документи, промпти, Skills і вихідний код не доводять, що повноцінний застосунок або зовнішні інтеграції вже налаштовані.
- Hooks залежать від довіри до робочої папки та підтримки середовищем. Якщо автоматичне привітання не спрацювало, запусти /onboarding вручну.

## Правила роботи
1. Читай README та master prompt/Skill потрібної системи.
2. Не вигадуй бренд-факти, конкурентів або результати.
3. Не публікуй контент, не надсилай DM і не змінюй зовнішні акаунти без явного підтвердження.
4. Не додавай у GitHub секрети, паролі, токени або приватні дані студентів.
