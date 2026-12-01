# Personal profiles — templates only

Ця папка містить **нейтральні шаблони**, а не персональні дані конкретної людини.

Під час першого запуску Claude проводить онбординг через Skill `/onboarding` і створює персональні файли локально в корені проєкту:

`.user-profile/`
- `voice.md` — Voice Profile;
- `brand-dna.md` — Brand DNA;
- `audience.md` — аудиторія;
- `profile.json` — структуровані налаштування;
- `onboarding-status.json` — стан онбордингу.

Папка `.user-profile/` додана до `.gitignore` та виключена з експортованого ZIP. Не додавай туди паролі, токени або приватні дані, які не потрібні для роботи Toolkit.

Кожен користувач має створювати власний профіль і затверджувати його. Не передавай персональний профіль автора Toolkit наступному користувачу.


## Додаткові нейтральні шаблони

- business-profile.template.md — діяльність і модель роботи;
- offers.template.md — каталог оферів;
- proof-bank.template.md — докази та дозволи на публікацію;
- voice-evidence.template.md — порожній Tone of Voice evidence ledger;
- design-system.template.md — дизайн-система зі статусом draft/approved.

Заповнені персональні версії створюй тільки в локальному .user-profile/; їх не можна комітити або включати до спільного ZIP.
