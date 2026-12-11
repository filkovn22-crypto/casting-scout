import os
import re
import requests
from bs4 import BeautifulSoup

# Каналы для поиска добавим на следующем этапе
CHANNELS = []

KEYWORDS = [
    "кастинг", "ищем актера", "ищем актёра",
    "съемки", "съёмки", "актер", "актёр",
    "массовка", "эпизод", "боец", "викинг",
    "бандит", "воин", "мужчина", "модель"
]

def main():
    print("КАСТИНГ-СКАУТ ЗАПУЩЕН")
    print("Проверка системы...")

    if not CHANNELS:
        print("Каналы пока не добавлены.")
        print("Ожидается настройка источников Telegram.")
        return

    for channel in CHANNELS:
        url = f"https://t.me/s/{channel}"

        try:
            response = requests.get(url, timeout=20)
            response.raise_for_status()
            soup = BeautifulSoup(response.text, "html.parser")

            posts = soup.select(".tgme_widget_message_text")

            for post in posts:
                text = post.get_text(" ", strip=True)
                if any(word in text.lower() for word in KEYWORDS):
                    print(f"\nНАЙДЕНО: {channel}")
                    print(text)

        except Exception as error:
            print(f"Ошибка {channel}: {error}")

if __name__ == "__main__":
    main()
