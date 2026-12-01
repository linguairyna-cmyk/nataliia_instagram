# Teacher App Builder

**Claude Code Skill:** `/app-builder`

Повний процес створення навчального застосунку, кабінету учня, клубу, LMS або Telegram Mini App.

## Послідовність
Інтерв'ю про викладача, аудиторію та навчальну модель → ролі, journeys, функції, тарифи й бізнес-правила → архітектура та дизайн → редагований UI-прототип із тестовими даними → погодження → production-код і перевірки → Supabase / Netlify / Telegram-файли за потреби → інструкція українською.

## Структура результату
Новий продукт створюється в `PROJECTS/<slug>/app/`:
- `01-discovery/` — продуктова документація;
- `02-prototype/` — перша інтерактивна версія;
- `03-app/` — погоджений застосунок;
- `supabase/` — migrations, RLS policies, functions, seed;
- `telegram/` — бот / Mini App за потреби;
- `docs/` — інструкції українською;
- `netlify.toml`, functions та `.env.example`.

Спочатку зрозумій, для кого продукт, яку проблему вирішує, як працює навчання і що критично для MVP. Реальні credentials додає власник у секретах середовища; не коміть їх. Не заявляй про deploy, якщо він не виконаний і не перевірений.


## Project Decision Log

Кожен app project має вести PROJECT_DECISION_LOG.md у 01-discovery/, за шаблоном PROJECTS/_TEMPLATES/PROJECT-DECISION-LOG.template.md. Читай його перед відновленням роботи; зберігай approved, rejected і deferred рішення без втрати історії. Не змінюй погоджений MVP або архітектуру без нового погодження.
