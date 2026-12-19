import requests


def main():
    response = requests.get("https://www.python.org/", timeout=10)
    response.raise_for_status()
    print(f"Адрес: {response.url}")
    print(f"Код ответа: {response.status_code}")
    print(f"Тип содержимого: {response.headers.get('content-type', 'не указан')}")


if __name__ == "__main__":
    main()
