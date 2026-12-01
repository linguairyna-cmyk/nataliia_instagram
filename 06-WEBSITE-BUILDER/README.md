# Website Builder

**Claude Code Skill:** `/website-builder`

Для сайту-візитки, сайту курсу, landing page, каталогу або багатосторінкового сайту.

## Послідовність
Інтерв'ю про мету, аудиторію, пропозицію й основну дію → sitemap, journeys, контентні блоки, інтеграції та SEO → дизайн-напрямок (кольори, типографіка, фото, компоненти, адаптивність) → редагований прототип → погодження → responsive production-сайт → перевірки → пакет Netlify та інструкція українською.

## Структура результату
Новий сайт створюється в `PROJECTS/<slug>/website/`:
- `01-discovery/` — brief, sitemap, journeys, design brief, SEO;
- `02-prototype/` — перший клікабельний прототип;
- `03-site/` — погоджена реалізація;
- `docs/` — контент, дизайн-система, інструкції;
- `netlify.toml`, functions та `.env.example` — за потреби.

Спочатку з'ясуй, що сайт має зробити для бізнесу. Не починай з кольорів без розуміння аудиторії, цілі та контенту.


## Project Decision Log

Кожен website project має вести PROJECT_DECISION_LOG.md у 01-discovery/, за шаблоном PROJECTS/_TEMPLATES/PROJECT-DECISION-LOG.template.md. Читай його перед відновленням роботи; зберігай approved, rejected і deferred рішення без втрати історії. Не змінюй погоджену структуру, дизайн або інтеграції без нового погодження.
