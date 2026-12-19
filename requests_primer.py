"""Среднее задание 2: использование зависимости requests."""
import requests


def main():
    url = "https://www.python.org/"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
    except requests.RequestException as error:
        print(f"Не удалось выполнить запрос: {error}")
        return

    print(f"Адрес: {response.url}")
    print(f"Код ответа: {response.status_code}")
    print(f"Тип содержимого: {response.headers.get('Content-Type', 'не указан')}")


if __name__ == "__main__":
    main()
