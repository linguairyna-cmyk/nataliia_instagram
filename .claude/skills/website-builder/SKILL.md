---
name: website-builder
description: >-
  Проводити інтерв'ю для створення сайту, готувати структуру, дизайн, тексти, прототип, production-файли та інструкцію розгортання на Netlify.
---

# Website Builder — від ідеї до готового сайту

Проведи власника через discovery, структуру сайту, контент і дизайн. Спочатку інтерв'ю та погодження прототипу, після цього — production files.

## 0. Контекст

Прочитай .user-profile/voice.md, brand-dna.md, audience.md, якщо існують. Перевір чи є попередній проєкт у PROJECTS/. Використовуй підтверджений контекст, не перепитуй повторно. Створи PROJECTS/<slug>/website/ після визначення задачі.


## Project Decision Log — mandatory memory

Canonical template: PROJECTS/_TEMPLATES/PROJECT-DECISION-LOG.template.md.

Website Builder creates PROJECTS/<slug>/website/01-discovery/PROJECT_DECISION_LOG.md. App Builder creates PROJECTS/<slug>/app/01-discovery/PROJECT_DECISION_LOG.md. Read it before every resumed task. PROPOSED is not APPROVED. APPROVED decisions are not changed silently. Preserve history through SUPERSEDED records and flag DECISION_DRIFT if code, documentation and log disagree.

## 1. Інтерв'ю — одне запитання за раз

З'ясуй:
- що це за сайт: landing page, сайт-візитка, сайт курсу, каталог, membership, блог, multi-page;
- головна бізнес-мета: заявки, продаж, реєстрація, бронювання, довіра, інформація;
- цільова аудиторія та її основний сценарій;
- продукти/послуги, ціни та підтверджені пропозиції;
- які сторінки потрібні й що має бути на кожній;
- яка інформація має бути на головному екрані;
- необхідні форми, email, оплата, календар, Telegram, аналітика, CRM чи інші інтеграції;
- мови, SEO, локалізація, домен, хостинг;
- наявні тексти, фото, відео, логотип, брендгайд і референси.

У 01-discovery/ створи PROJECT_DECISION_LOG.md за шаблоном PROJECTS/_TEMPLATES/PROJECT-DECISION-LOG.template.md і лінкуй його з README проєкту.

## 2. Візуальна система

Уточни або допоможи обрати:
- візуальний характер і бажане враження;
- палітру з HEX-кодами, основні й акцентні кольори, контраст;
- шрифти для заголовків і тексту, підтримку української/потрібних мов, ліцензію та доступність;
- типографічну шкалу, ширину контенту, відступи, сітку;
- стиль кнопок, форм, карток, навігації, ілюстрацій/фото;
- мобільний вигляд та breakpoints;
- accessibility: контраст, keyboard navigation, focus states, semantic structure.

Якщо користувач не знає, запропонуй 2–3 узгоджені дизайн-напрямки й попроси вибрати/зміксувати. Не підбирай шрифти, не перевіривши їхню мовну підтримку та умови використання.

## 3. Структура та контент

Після інтерв'ю створити артефакти в PROJECTS/<slug>/website/01-discovery/:
- WEBSITE_BRIEF.md;
- SITEMAP.md;
- USER_JOURNEYS.md;
- CONTENT_REQUIREMENTS.md;
- DESIGN_BRIEF.md;
- SEO_BRIEF.md;
- INTEGRATIONS.md;
- OPEN_QUESTIONS.md.

Для кожної сторінки опиши мету, аудиторію, блоки, повідомлення, CTA та потрібні докази. Не вигадуй відгуки, цифри, сертифікати, результати, клієнтів чи гарантії.

## 4. Перший редагований артефакт

Створи clickable/editable prototype з головними сторінками/секціями:
- реалістичний user flow;
- desktop/mobile layouts;
- компоненти й navigation;
- тестові, не реальні персональні дані;
- текстові заглушки явно позначені.

Якщо середовище підтримує previewable artifact — скористайся ним. Інакше зроби прототип в PROJECTS/<slug>/website/02-prototype/ як окремий HTML/CSS/JS або поточний frontend stack.

Покажи Sitemap, тексти ключових блоків, палітру, шрифти та прототип. Запиши правки. **Production-сайт створюй тільки після погодження структури, текстів і дизайну.**

## 5. Production website

Після погодження:
- реалізуй усі потрібні сторінки;
- зроби responsive design і доступність;
- оптимізуй images, fonts, loading і performance;
- додай metadata, titles, descriptions, Open Graph, sitemap.xml, robots.txt, favicon;
- додай форми з валідацією та безпечним серверним прийомом даних, якщо вони потрібні;
- інтегруй тільки погоджені зовнішні сервіси;
- не вставляй API keys або секрети у frontend;
- не додавай трекери без погодження й необхідних privacy notices;
- створи README_UA.md, DESIGN_SYSTEM.md, CONTENT_FINAL.md і CHANGELOG.md.

## 6. Netlify

Підготуй:
- netlify.toml з правильними build/publish settings;
- redirects/rewrites;
- Netlify Functions для секретної логіки/форм, якщо потрібно;
- .env.example;
- NETLIFY_DEPLOY_UA.md з інструкцією імпорту репозиторію, build settings, environment variables, preview deploys, production deploy, custom domain і SSL.

Не клади реальні credentials у файли. Не стверджуй, що сайт опублікований, поки deploy не виконаний і не перевірений.

## 7. Фінальні перевірки та погодження

Перевір:
- build, lint, typecheck, tests, якщо налаштовані;
- усі посилання, меню, форми та сторінки;
- мобільний вигляд;
- accessibility basics, SEO metadata, performance;
- відсутність секретів у коді.

Заверши інструкцією українською: що потрібно встановити, як запустити локально, як завантажити в GitHub, як під'єднати Netlify і домен, куди вставити env variables, як оновлювати сайт.

Покажи, що реально протестовано, що є припущенням і які дії лишаються власнику.
