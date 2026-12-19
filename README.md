Сиренко Максим Романович, группа 220042-11, вариант 6, лабораторная работа № 8



1. **Среднее, № 6 — настройка flake8:** `.flake8` содержит настройки проверки, `flake8_primer.py` — пример проверяемой программы.
2. **Среднее, № 8 — CLI с argparse:** `argparse_primer.py` выводит приветствие; имя и количество повторов задаются в командной строке.
3. **Среднее, № 2 — зависимость requests через Poetry:** `requests_primer.py` выполняет HTTP-запрос, а зависимость `requests` указана в `pyproject.toml`.
4. **Повышенное, № 4 — CLI-калькулятор:** `calculator_cli.py` запускается через команду `labcalc`, заданную в `pyproject.toml`.
5. **Повышенное, № 10 — слои приложения:** `studenty_data.py` отвечает за хранение данных, `studenty_service.py` — за проверки и правила работы со студентами.

## Установка

Нужен Python 3.9 или новее. Откройте терминал в папке с файлами и установите инструменты:

```bash
python -m pip install -r requirements.txt
```

Затем установите зависимости проекта через Poetry:

```bash
poetry install
```

В `pyproject.toml` в секции `[tool.poetry.dependencies]` указана зависимость `requests`. Её также можно добавить командой:

```bash
poetry add requests
```

## Запуск

**1. Проверка flake8**

```bash
python -m flake8 flake8_primer.py
```

Если ошибок нет, команда ничего не выведет. Файл .flake8 содержит настройки проверки.

**2. Аргументы командной строки**

```bash
python argparse_primer.py Анна --times 2
```
Команда выводит приветствие для указанного имени столько раз, сколько указано в параметре --times.
Справка по параметрам:

```bash
python argparse_primer.py --help
```

**3. Запрос через requests**

```bash
poetry run python requests_primer.py
```

Программа обратится к сайту `python.org` и выведет адрес, код ответа и тип содержимого. Для запуска нужен интернет.Зависимость `requests` указана в `pyproject.toml`.

**4. CLI утилита с poetry - Калькулятор через Poetry**

```bash
poetry run labcalc add 8 2
poetry run labcalc div 8 2
poetry run labcalc --help
```

Операции: `add` — сложение, `sub` — вычитание, `mul` — умножение, `div` — деление.

**5. Сервисный слой и data-слой**

```bash
python studenty_service.py
```

Для этого запуска файлы studenty_service.py и studenty_data.py должны находиться рядом. Программа добавит и выведет двух студентов; при завершении данные исчезнут.

## Файлы зависимостей

- `requirements.txt` содержит общие инструменты: `requests`, `flake8` и `poetry`.
- `pyproject.toml` управляет проектом Poetry, содержит `requests` и команду `labcalc`.

