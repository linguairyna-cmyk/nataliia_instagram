# Advanced Workflow — HasData Instagram MCP

Це додатковий, необов'язковий спосіб структурованого збору публічних Instagram-даних. Основний метод AI LAB для уроку 2.2 — Claude in Chrome. Переходь до HasData лише за явним вибором користувача або коли користувач погодився на Advanced Workflow після обмежень браузерного способу.

## Що дає HasData

За документацією сервісу remote MCP може надавати read-only інструменти для публічних профілів, дописів, Reels і коментарів. Фактичний набір інструментів перевіряй у поточній сесії; не припускай наявності конкретних tools.

HasData — сторонній сервіс збору публічних даних, не офіційний Meta API. Він не підключає власний Instagram-акаунт користувача, не відкриває приватні профілі й не надає внутрішні Instagram Insights.

## Підключення remote MCP

- HasData account: https://app.hasdata.com/sign-up
- Remote endpoint: `https://mcp.hasdata.com/api/mcp?apis=instagram`
- Transport: streamable HTTP
- Auth: OAuth через HasData, якщо доступний у поточному клієнті; резервно — protected request header `x-api-key` у налаштуваннях Connector.

Налаштування виконується через Custom Connector у підтримуваному Claude-клієнті. Не запускай локальний сервер, Python/Node, terminal setup або Meta Developer App. Не вставляй API key у чат, промпт, `.env`, `.mcp.json`, Markdown або GitHub.

## Практичний процес

1. Додай remote MCP URL як Custom Connector у Claude.
2. Заверши OAuth або додай `x-api-key` у захищені Request Headers.
3. Увімкни Connector у потрібній розмові.
4. Перевір фактичні назви й схеми read-only tools.
5. Запусти `competitor-research` у Advanced Workflow режимі та проаналізуй ті профілі й матеріали, які реально повернув сервіс.
6. Сформуй `Competitor-Research-YYYY-MM-DD.md` за шаблоном `01-INSTAGRAM-AI-MANAGER/templates/COMPETITOR-RESEARCH-REPORT.template.md` і прикріпи файл до чату.

## Вартість та межі

Документація HasData на момент останньої перевірки вказувала 10 credits за успішний tool call і 1 000 безкоштовних credits на місяць; умови можуть змінюватися. Перевір поточні тарифи у HasData dashboard перед великим збором.

Кожна сторінка може повертати до 12 матеріалів, але точна кількість залежить від фактичної відповіді. Не припускай повноти архіву. Лайки, коментарі та plays не доводять reach, saves, watch time, retention, leads, conversions або sales. Метадані Reel не означають, що відео було переглянуте.

## Посилання

- [HasData Instagram MCP](https://hasdata.com/mcp/instagram)
- [HasData MCP GitHub](https://github.com/HasData/instagram-mcp)
- [HasData Dashboard](https://app.hasdata.com/)
- [Claude Custom Connectors](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp)