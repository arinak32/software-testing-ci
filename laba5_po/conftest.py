"""Общие настройки pytest для тестов API.

base_url — адрес API (как переменная baseUrl в коллекции Postman).
api      — сессия requests с общими заголовками; одна на все тесты.
"""

import os

import pytest
import requests

DEFAULT_BASE_URL = "https://jsonplaceholder.typicode.com"
USER_ID = 1          # как переменная userId в Postman
MAX_RESPONSE_TIME = 3  # секунды, как проверка времени ответа в Postman


@pytest.fixture(scope="session")
def base_url():
    # Адрес можно переопределить переменной окружения BASE_URL
    return os.environ.get("BASE_URL", DEFAULT_BASE_URL).rstrip("/")


@pytest.fixture(scope="session")
def api():
    session = requests.Session()
    session.headers.update({"Accept": "application/json"})
    yield session
    session.close()


def check_common(response):
    """Общие проверки для всех запросов (как скрипт уровня коллекции в Postman)."""
    assert response.elapsed.total_seconds() < MAX_RESPONSE_TIME
    assert "application/json" in response.headers["Content-Type"]
