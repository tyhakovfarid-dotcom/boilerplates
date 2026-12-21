\# Telegram Bot Boilerplate (Python)



Минимальный асинхронный каркас Telegram-бота на `python-telegram-bot` (v20+) с базовым логгером и `safe\_edit`.



\## Структура

\- `bot\_boilerplate.py` — точка входа, `/start` и роутинг кнопок

\- `tg\_handles\_boilerplate.py` — хендлеры кнопок (`hello\_world`, `menu`)

\- `tg\_utils\_boilerplate.py` — `safe\_edit` для безопасного редактирования сообщений

\- `database\_boilerplate.py` — чтение токена из `api.json` и запись логов

\- `api.json` — файл с токеном (в `.gitignore`)



\## Запуск

1\. Создай и активируй окружение:

&#x20;  ```bash

&#x20;  python3 -m venv .venv

&#x20;  source .venv/bin/activate

\- `кошка пингвин: ну наконец то ты дописал этот ридми который прочитают 5 людей`