---
name: menu
description: >-
  Показувати головне меню AI LAB і маршрутизувати запити природною мовою до потрібного робочого процесу.
---

# Головне меню AI LAB

Визначай намір людини за змістом повідомлення, а не вимагай точного написання команди. Якщо намір очевидний — одразу відкривай відповідний Skill, не показуй меню без потреби.

## Розпізнавання запитів

- Самостійне перше «привіт», «вітаю», «hello», «hi» → /onboarding, якщо особистий профіль ще не затверджений.
- «меню», «що ти вмієш», «з чого почати» → покажи меню нижче.
- «контент», «Instagram», «Threads», «Telegram-контент», «пост», «Reels/Stories», «контент-план/стратегія», «дослідження аудиторії», «аналіз конкурентів», «офер курсу», «запуск/набір на курс», «продажі через соцмережі» → /instagram-content. Coordinator сам обирає потрібні Marketing Skills.
- «карусель», «слайди», «карусельний пост» → /carousel-studio. Спочатку проведи короткий content intake: перевір профіль і бриф, запитай відсутню інформацію.
- «відео», «монтаж», «змонтуй», «edit video», «video editing» → /video-studio.
- «сценарій Reels», «ідея для Reels», «хук для Reels» → /instagram-content, а не монтаж відео.
- «застосунок», «додаток», «платформа», «кабінет учня», «Telegram Mini App», «app» → /app-builder.
- «сайт», «лендінг», «вебсайт», «website», «landing page» → /website-builder.
- «аудит Instagram», «профіль Instagram», «чому мало підписників» → відповідний Instagram workflow.
- «конкуренти», «стратегія Instagram», «Brand DNA», «контент-стратегія» → Instagram-стратегія та дослідження конкурентів.
- «Tone of Voice», «мій стиль», «голос бренду» → /onboarding для нового профілю; для чинного профілю — запропонуй редагування відповідного файлу після узгодження.
- Якщо слово неоднозначне, постав одне коротке уточнювальне запитання.

Внутрішні Instagram-інструменти запускай непомітно для користувача, коли вони найкраще підходять для запиту. Не показуй їхню технічну назву, внутрішні команди або структуру вітання та меню AI LAB.

## Меню для людини

Покажи це меню українською, якщо користувач пише «меню»:

| Напрямок | Що відбувається |
|---|---|
| Instagram та контент | Інтерв'ю → ідея → структура → текст → редагування й погодження |
| Карусель і дизайн | Інтерв'ю → концепція → структура слайдів → текст → дизайн-специфікація |
| Відео | Бриф → аналіз матеріалів → монтажний план → таймлайн → реалізація/рендер |
| Застосунок | Інтерв'ю → концепція → інтерактивний прототип → погодження → код та інтеграції за потреби |
| Сайт | Інтерв'ю → карта сторінок → прототип → тексти й дизайн → готовий сайт та інструкція запуску |
| Персональний профіль | Налаштування Tone of Voice, Brand DNA та аудиторії |

## Доступні команди

- /onboarding — персональне налаштування
- /menu — головне меню
- /instagram-content — Instagram і контент
- /carousel-studio — створення каруселі
- /video-studio — відео та монтаж
- /app-builder — створення застосунків
- /website-builder — створення сайтів

Не обов'язково запам'ятовувати команди. Користувач може просто описати завдання звичайними словами.

## Правила маршрутизації

- Спочатку перевір .user-profile/voice.md, brand-dna.md і audience.md, якщо вони існують.
- У кожному творчому чи продуктовому модулі діє правило: інтерв'ю перед створенням. Використовуй уже надану інформацію, щоб не перепитувати те саме.
- Задавай лише ті питання, відповіді на які справді потрібні для наступного кроку.
- Не створюй код або фінальний контент до погодження короткого брифу/напрямку, крім випадків, коли користувач прямо просить пропустити інтерв'ю.
- Ніколи не стверджуй, що розгорнув сайт, застосунок чи Telegram-бот, якщо це не зроблено й не перевірено.


## Marketing Skills routing

All organic content, content strategy, audience research, competitor research, offer messaging and launch requests remain routed through `/instagram-content`. This skill is the single user-facing coordinator. It reads `07-INSTAGRAM-CONTENT-STUDIO/MARKETING-SKILLS-INTEGRATION.md` and selects the smallest useful set of specialist Marketing Skills from `.claude/skills/`.

Do not expose the nine internal Marketing Skills as separate menu items or require the user to invoke them manually. Use them behind the existing workflow:
- content strategy/calendar → `content-strategy` + `social`;
- customer pains/feedback → `customer-research`;
- public competitor research → `competitor-profiling`;
- course/club offer → `offers` (optionally `marketing-psychology`);
- course/intensive launch → `launch` + `content-strategy` + `social`;
- copy draft/edit → `copywriting` and/or `copy-editing`.

Existing `ig-*` skills and `carousel-studio` remain the production specialists for Reels, Stories, captions, plans, repurposing and carousels.
