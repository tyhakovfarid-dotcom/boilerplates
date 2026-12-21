from datetime import datetime
import os
import json

#я уважаю ваш выбор так что кроме базового логгера и гет токена тут нету ничего лишнего

def get_token():
    #получаем токен с api.json
    with open('api.json', 'r') as f:
        return json.load(f)["TOKEN"]


def log_write(user_id, log_message):
    #проверка на наличие лог папки
    if not os.path.exists("logs/"):
        os.makedirs("logs")
    #создаем переменную с путем до файла лога
    file_path = f"logs/{user_id}.log"
    #проверяем есть ли файл лога
    if not os.path.exists(file_path):
        with open(file_path, "w", encoding="utf-8") as f:
            f.write("--- Лог создан ---\n")
    with open(file_path, "a", encoding="utf-8") as f:
        time_now = datetime.now().strftime("%H:%M:%S")
        f.write(f"[{time_now}] {log_message}\n")

# а здесь, да снова кошка пингвин