# AI LAB — звірка репозиторію з навчальною програмою

**Програма:** 1 підготовчий модуль + 4 тижні практики
**Гілка:** ai-lab-clean
**Дата аудиту:** 2026-11-29

## Загальний висновок

Структура репозиторію відповідає логіці чотирьох тижнів: персональна база → контент → креативне виробництво → цифрові продукти. Найкраще покриті окремі інструменти та робочі процеси. Найбільша різниця між обіцянкою програми й технічною готовністю — у фонових інтеграціях, реальному автоматичному монтажі/доставці відео, підключеній Instagram-аналітиці та зовнішньому навчальному середовищі.

Наявність prompt/Skill означає методичну підготовку, а не автоматично готову інтеграцію чи виконаний результат.

## Матриця відповідності

| Етап | Програмний зміст | Що є у ai-lab-clean | Оцінка |
|---|---|---|---|
| Підготовчий модуль | Claude Pro, різні продукти Claude, моделі, Project, промпти, Notion Prompt Library, troubleshooting | START_CLAUDE_CODE_UA.md, Repository Guide, CLAUDE.md, project-local Skills, шаблони та інструкції | Частково: базовий запуск і правила є; повний уроковий курс моделей, підписки та Notion Prompt Library не є реалізованою функцією репозиторію |
| Week 01 — база AI | Розпаковка людини, професійний шлях, продукти, позиціонування, аудиторія, Instagram/конкуренти, Tone of Voice, Claude Project | Onboarding Skill, профільні шаблони, Instagram Agent Skills, Instagram AI Manager docs, Week 01 Research protocol, Tone of Voice Evidence System | Сильне методичне покриття; реальне створення Claude Project і погодження профілю виконуються в робочому середовищі |
| Week 02 — Content Machine | Контент-стратегія, місячний план, хуки, Reels, Stories, storytelling, каруселі, адаптація каналів | 13 Instagram Skills, Instagram Content Studio, Carousel Studio, templates/prompts та документація | Сильне workflow-покриття; Insights/Buffer та публікація не підключені автоматично від наявності Skill |
| Week 03 — Creative Studio | Design System, референси, каруселі, монтаж Reels, анімації, ефекти, повторне використання стилю | Carousel Studio, Design System integration, Animation Logic PDF, motion-effects-pack.tsx, оновлений chat-first REEL AI STUDIO | Креативна методика є; автоматичний відеомонтаж і вкладення MP4 у Claude chat залежать від proof of concept і backend |
| Week 04 — Digital Infrastructure | Website, форми/CTA/Telegram, Netlify, App, Supabase, Telegram bot/Mini App, база даних | Website Builder Skill і templates; App Builder Skill і templates; Project Decision Log; Netlify/Supabase/Telegram workflows | Сильне проєктне покриття; немає універсального вже розгорнутого website/app — кожен реальний проєкт реалізується окремо |

## Підготовчий модуль

Є стартова інструкція, карта репозиторію, CLAUDE.md, onboarding, project-local Skills, базові правила безпеки й маршрутизації.

Не слід вважати вже наявним: оплачену Claude Pro/Max підписку, автоматично створений Claude Project, зовнішній Notion Prompt Library, live Zoom зустрічі, підключений Telegram classroom або всі уроки програми. Це окрема організація курсу й навчальної інфраструктури.

## Week 01 — персональна база й Instagram Research

Є інтерв'ю про людину, професію, бізнес, позиціонування, метод, офери, аудиторію, докази, голос і візуальну систему; Tone of Voice ledger, який відокремлює усні й письмові зразки та не робить правило з одного прикладу; дослідження власного Instagram і 5–10 кандидатів; відбір рівно п'яти активних конкурентів після погодження.

Обмеження: private Insights не виводяться з публічних даних. Конкурентний моніторинг не використовує масовий scraping. Claude Project не працює у фоні лише через наявність prompt.

## Week 02 — контент

Є Skills для audit, captions, carousel, comments, DM drafts, humanisation, planning, profile, Reel scripts, replies, repurposing, stories і viral research. Перевірити під час проходження: чи кожен Skill читає затверджені профілі; чи контент-план враховує реальні офери та цілі; чи метрики імпортовані з достовірного джерела. Публікація й DM лишаються approval-gated.

## Week 03 — Creative Studio

Є Carousel Studio workflow із текстовим/дизайн-погодженням, референсами, фото, QA та експортуванням; персональна Design System; вихідні анімаційні правила й TSX-ефекти.

REEL AI STUDIO погоджено як чат-агент: Google Drive — лише input, готовий MP4 повертається вкладенням у той самий чат, фінальні ролики не зберігаються у Drive. Proactive notification у чинний Claude chat і attachment delivery потребують proof of concept.

## Week 04 — Website & App Builder

Є два discovery-first Skills, шаблони брифів, архітектури, data model, design brief, sitemap, SEO та MVP; один канонічний Project Decision Log; інструкції для Netlify, Supabase та Telegram.

Не є автоматично готовим: опублікований сайт, активна Supabase database, Telegram bot, власний домен, реальні форми або учнівський mini app.

## Критичні перевірки перед повною готовністю

1. Протестувати onboarding на різних профілях.
2. Перевірити розділення spoken, written, interview і preferred Tone of Voice.
3. Виконати Week 01 research на реальному профілі та 5–10 кандидатах; погодити п'ять active accounts.
4. Пройти workflow Instagram Skills, включно з читанням затверджених персональних файлів.
5. Створити карусель із затвердженою Design System та пройти три approval gates.
6. Пройти REEL AI STUDIO proof of concept: Drive detection → chat approval prompt → render → MP4 attachment → revision → cleanup.
7. Створити тестові Website та App projects, повернутися в новій сесії та перевірити відновлення за Project Decision Log.
8. Окремо протестувати deploy, Supabase RLS, Telegram auth і форми на реальному проєкті, якщо це входить у MVP.

## Статус

**Методична/документаційна відповідність:** висока.
**Функціональна відповідність:** часткова до проходження acceptance tests і зовнішніх proof of concept.
**Готовність усієї програми:** репозиторій є набором системних інструментів і матеріалів; він не містить усі відеоуроки, live-сесії, Notion course space, запущений Telegram classroom або реальні outputs кожного учасника.
