"""Общие настройки pytest.

Фикстура site_server один раз запускает локальный веб-сервер со стендом.
Фикстура browser один раз запускает браузер на все тесты (это быстрее,
чем открывать новый браузер для каждого теста). Фикстура driver выдаёт
браузер тесту, а после теста очищает его, чтобы тесты не зависели друг от друга.
"""

import pytest

from browser import BASE_URL, create_driver, start_server


@pytest.fixture(scope="session", autouse=True)
def site_server():
    server = start_server()     # запуск сервера перед всеми тестами
    yield server
    server.shutdown()           # остановка сервера после всех тестов


@pytest.fixture(scope="session")
def browser():
    driver = create_driver()    # браузер запускается один раз
    yield driver
    driver.quit()               # и закрывается после всех тестов


@pytest.fixture
def driver(browser):
    yield browser               # тест получает готовый браузер
    # Очистка после теста: выход из учётной записи и удаление данных сайта
    browser.get(BASE_URL + "/index.html")
    browser.delete_all_cookies()
    browser.execute_script("window.sessionStorage.clear(); window.localStorage.clear();")
