# Тестирование программного обеспечения — автотесты в CI/CD

[![Run tests](https://github.com/arinak32/software-testing-ci/actions/workflows/run-tests.yml/badge.svg)](https://github.com/arinak32/software-testing-ci/actions/workflows/run-tests.yml)

Лабораторная работа № 9 «Интеграция автоматизированных тестов в CI/CD (GitHub Actions)».
Куликова А. Д., группа 231-333, Московский Политех.

При каждом `push` и `pull request` GitHub Actions автоматически запускает автотесты
из предыдущих лабораторных работ. Конфигурация — `.github/workflows/run-tests.yml`.

| Папка | Лабораторная | Что тестируется | Инструменты |
|---|---|---|---|
| `laba3_po` | ЛР3 — первые автотесты | Страница входа (свой сайт) | Selenium WebDriver, pytest |
| `laba4_po` | ЛР4 — Page Object | Контактная форма (свой сайт) | Selenium, Page Object, pytest |
| `laba5_po` | ЛР5 — тестирование API | JSONPlaceholder `/users` | requests, jsonschema, pytest |
| `laba6_po` | ЛР6 — модульные тесты | Класс `Calculator` | pytest, pytest-cov |

## Что делает workflow

1. Запускает виртуальную машину **Ubuntu** (`runs-on: ubuntu-latest`).
2. Получает код репозитория (`actions/checkout`).
3. Устанавливает **Python 3.12** (`actions/setup-python`).
4. Устанавливает зависимости из `requirements.txt` каждой лабораторной.
5. Запускает тесты командой **`pytest`** (Selenium-тесты — в браузере Chrome без окна).
6. Сохраняет отчёт `report.xml` как артефакт.

Каждая лабораторная — отдельная задача в матрице (`strategy.matrix`), задачи идут параллельно.

## Локальный запуск

```bash
cd laba6_po
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
pytest
```
