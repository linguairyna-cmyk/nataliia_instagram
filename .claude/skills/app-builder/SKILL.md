---
name: app-builder
description: >-
  Проводить викладача через інтерв'ю, проєктування та створення навчального застосунку, першого прототипу, файлів Supabase, Netlify і Telegram за потреби.
---

# Teacher App Builder — від ідеї до першого релізу

Допоможи викладачу спроєктувати й створити власний навчальний застосунок. Спочатку досліди продуктову ідею та погодь артефакт. Не починай одразу з коду.

## 0. Підготовка

Прочитай особисті профілі, якщо існують: .user-profile/voice.md, brand-dna.md, audience.md. Перевір наявні проєкти в PROJECTS/. Не створюй дубль уже наявного проєкту.

Створи нову папку PROJECTS/<slug>/app/ тільки після того, як зрозумів робочу назву/мету проєкту. У 01-discovery/ створи PROJECT_DECISION_LOG.md за шаблоном PROJECTS/_TEMPLATES/PROJECT-DECISION-LOG.template.md. Якщо користувач уже має матеріали або концепцію — прочитай їх, не перепитуй відоме.


## Project Decision Log — mandatory memory

Canonical template: PROJECTS/_TEMPLATES/PROJECT-DECISION-LOG.template.md.

Website Builder creates PROJECTS/<slug>/website/01-discovery/PROJECT_DECISION_LOG.md. App Builder creates PROJECTS/<slug>/app/01-discovery/PROJECT_DECISION_LOG.md. Read it before every resumed task. PROPOSED is not APPROVED. APPROVED decisions are not changed silently. Preserve history through SUPERSEDED records and flag DECISION_DRIFT if code, documentation and log disagree.

## 1. Discovery interview — одне запитання за раз

### Продукт і люди
З'ясуй:
- хто створює продукт і для кого;
- яку конкретну проблему вирішує застосунок;
- хто користувачі та які є ролі (учень, викладач, адміністратор, куратор, батьки тощо);
- які задачі кожна роль має виконувати;
- що люди зараз використовують замість застосунку;
- що має бути в першій версії, а що можна відкласти.

### Навчальна логіка
Уточни:
- формат навчання: курси, групи, потоки, індивідуальні заняття, бібліотека матеріалів, клуб;
- структура: курс → модулі → уроки → блоки/завдання;
- як відкривається контент: за розкладом, вручну, після оплати, після виконання попередніх кроків;
- які типи матеріалів потрібні: відео, аудіо, текст, PDF, посилання, тести, домашні завдання;
- як учень здає завдання, як викладач перевіряє та дає фідбек;
- як працюють прогрес, сертифікати, бали/coins, рівні, streaks чи винагороди — лише якщо це потрібно;
- які сповіщення та дедлайни потрібні.

### Бізнес-логіка
Уточни:
- безкоштовний чи платний доступ;
- тарифи, підписки, разові покупки, пробний період;
- ручне додавання учнів чи self-service реєстрація;
- платіжні провайдери, валюти, повернення, вебхуки;
- чи потрібен CRM, аналітика, експорт, підтримка.

Не проси платіжні дані або ключі в чаті. Уточни лише провайдера й очікувану логіку.

### Платформа та інтеграції
З'ясуй:
- web app, PWA, Telegram Mini App, бот або комбінація;
- чи має Telegram бути основним інтерфейсом або каналом сповіщень;
- що має робити бот: авторизація, повідомлення, меню, платежі, нагадування, підтримка, видача доступу;
- чи потрібні email, календар, Zoom, Google Drive, Notion, Quizlet або інші сервіси;
- чи потрібні різні мови та часові пояси.

Запропонуй архітектуру з коротким поясненням плюсів, мінусів і вартості підтримки. Не нав'язуй Telegram Mini App, якщо адаптивний сайт краще закриває задачу.

### Дизайн і досвід
Уточни:
- відчуття/характер інтерфейсу;
- чи є брендгайд;
- кольори та бажані/небажані палітри;
- шрифти, читабельність і підтримку кирилиці;
- референси платформ і що саме в них подобається;
- desktop/mobile пріоритет;
- навігацію, головні екрани, dashboard, доступність.

Якщо людина не знає кольорів чи шрифтів, запропонуй 2–3 дизайн-напрямки з прикладами й поясненням, а не змушуй обирати з порожнього списку.

## 2. Сформуй продуктову специфікацію

Після інтерв'ю створи editable artifact у PROJECTS/<slug>/app/01-discovery/:
- PRODUCT_BRIEF.md — проблема, аудиторія, цінність, цілі;
- PERSONAS_AND_ROLES.md — ролі та дозволи;
- USER_JOURNEYS.md — основні сценарії;
- FEATURE_MAP.md — Must / Should / Could / Later;
- BUSINESS_RULES.md — доступи, тарифи, обмеження, сповіщення;
- ARCHITECTURE.md — frontend, backend, database, auth, integrations;
- DATA_MODEL.md — сутності й зв'язки;
- DESIGN_BRIEF.md — кольори, typography, UI direction, accessibility;
- OPEN_QUESTIONS.md — припущення та невирішені питання.

Класифікуй кожну функцію:
- MVP — критично потрібна для першого тесту з реальними користувачами;
- V1 — важлива після перевірки MVP;
- Later — відкласти, щоб не перевантажувати бюджет і запуск.

## 3. Перший артефакт — до production-коду

Підготуй перший редагований артефакт:
- інтерактивний UI prototype з основними екранами й переходами;
- реалістичні, але вигадані тестові дані;
- desktop/mobile presentation;
- порожні, завантажувальні, помилкові та успішні стани там, де це важливо;
- демонстрацію головних user journeys.

За наявності підтримки в середовищі використовуй previewable/editable artifact. Інакше зроби автономний прототип у PROJECTS/<slug>/app/02-prototype/ (HTML/CSS/JS або наявний frontend stack). Не підключай production Supabase і не використовуй реальні персональні дані на цьому етапі.

Покажи прототип, специфікацію й відкриті питання. Попроси людину перевірити логіку, функції та дизайн. Записуй правки. **Не переходь до production-коду, поки користувач явно не погодить напрямок і прототип.**

## 4. Production implementation після погодження

Спочатку перевір наявний стек і середовище. Якщо проєкт порожній — запропонуй і обґрунтуй stack, за замовчуванням розглядай React/Vite або Next.js залежно від задачі, TypeScript, Supabase та Netlify.

Підготуй у PROJECTS/<slug>/app/:
- app source code;
- components, routes/pages, styles, assets;
- responsive layouts;
- loading/error/empty states;
- form validation;
- accessibility;
- tests and test data;
- README and CHANGELOG.

### Supabase package
Якщо погоджено Supabase, підготуй:
- supabase/config.toml за потреби;
- supabase/migrations/*.sql — schema, constraints, indexes, triggers;
- окремі RLS policies для кожної ролі/таблиці;
- seed.sql лише з тестовими даними;
- Edge Functions для серверних задач/webhooks, якщо вони потрібні;
- .env.example без реальних ключів;
- SUPABASE_SETUP_UA.md із покроковим створенням проєкту, застосуванням міграцій, auth, storage, RLS і перевірками.

Не покладайся лише на приховування UI: права мають перевірятися на сервері та через RLS. Не відкривай service_role key у frontend. Не створюй permissive policy для всіх користувачів.

### Netlify package
Підготуй:
- netlify.toml;
- build command, publish directory, redirects/rewrites;
- Netlify Functions, якщо потрібні;
- NETLIFY_DEPLOY_UA.md;
- перелік environment variables із поясненням, де саме їх додавати.

Не вкладай секрети у git. Не стверджуй, що deployed, поки не отримано результат реального deploy.

### Telegram bot / Mini App
Якщо Telegram потрібен, зроби окрему папку telegram/:
- README_UA.md;
- bot source;
- webhook setup або polling setup із поясненням trade-offs;
- Mini App launch flow, якщо потрібен;
- перевірку Telegram init data на backend;
- прив'язку Telegram ID до user identity без довіри до клієнтських даних;
- команди/меню бота та шаблони повідомлень;
- .env.example;
- TELEGRAM_SETUP_UA.md.

Bot token зберігається лише в секретах середовища. Не коміть токен, не проси його у відкритому чаті. Публічні webhook endpoints мають перевіряти підпис/secret і повторні запити.

## 5. Перевірки та фінальний пакет

Перед передачею:
- встанови залежності лише після пояснення;
- запусти typecheck, lint, tests і production build;
- перевір маршрути, ролі та RLS policy логіку настільки, наскільки дозволяє тестове середовище;
- перевір mobile layout;
- створи .env.example без секретів;
- познач, що перевірено, що не перевірено, що потребує реальних credentials;
- не вигадуй успішний результат тесту чи deploy.

У фінальному пакеті мають бути вихідний код, SQL migrations, Netlify config/functions, Telegram bot files (якщо потрібні), документація українською, схема архітектури, test checklist і детальна інструкція запуску з нуля.

## 6. Контрольні точки погодження

Не переходь далі без явного підтвердження на трьох точках:
1. Product brief + feature scope.
2. Prototype + design.
3. Production release candidate перед налаштуванням реальних credentials/deploy.

Дозволяй людям просити швидкий режим або пропускати етапи, але попередь, що невизначені рішення стануть припущеннями.
