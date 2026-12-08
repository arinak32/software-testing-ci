"""Автотесты API пользователей. Повторяют тесты коллекции Postman.

Каждый класс соответствует одному запросу коллекции,
каждый метод test_... — одному pm.test(...).
"""

import re

import pytest
from jsonschema import validate

from conftest import USER_ID, check_common
from schemas import USER_SCHEMA

NEW_USER = {
    "name": "Арина Куликова",
    "username": "arina_k",
    "email": "arina.k@example.com",
    "address": {"street": "Большая Семёновская", "city": "Москва", "zipcode": "107023"},
    "phone": "+7 900 123-45-67",
}

UPDATED_USER = {
    "name": "Leanne Graham-Smith",
    "username": "Bret",
    "email": "leanne.new@example.com",
    "phone": "+7 999 000-00-01",
}


# --- Запросы выполняются один раз на модуль, тесты проверяют их ответы ---


@pytest.fixture(scope="module")
def list_response(api, base_url):
    """Ответ на запрос 1: GET /users."""
    return api.get(f"{base_url}/users")


@pytest.fixture(scope="module")
def user_response(api, base_url):
    """Ответ на запрос 2: GET /users/1."""
    return api.get(f"{base_url}/users/{USER_ID}")


@pytest.fixture(scope="module")
def missing_response(api, base_url):
    """Ответ на запрос 3: GET /users/9999."""
    return api.get(f"{base_url}/users/9999")


@pytest.fixture(scope="module")
def created_response(api, base_url):
    """Ответ на запрос 4: POST /users."""
    return api.post(f"{base_url}/users", json=NEW_USER)


@pytest.fixture(scope="module")
def updated_response(api, base_url):
    """Ответ на запрос 6: PUT /users/1."""
    return api.put(f"{base_url}/users/{USER_ID}", json=UPDATED_USER)


class TestGetUsersList:
    """1. GET /users — список пользователей."""

    def test_common_checks(self, list_response):
        check_common(list_response)

    def test_status_200(self, list_response):
        assert list_response.status_code == 200

    def test_list_of_10_users(self, list_response):
        users = list_response.json()
        assert isinstance(users, list)
        assert len(users) == 10

    def test_each_user_has_keys(self, list_response):
        for user in list_response.json():
            assert {"id", "name", "email"} <= user.keys()

    def test_ids_are_unique(self, list_response):
        ids = [user["id"] for user in list_response.json()]
        assert len(set(ids)) == len(ids)


class TestGetUser:
    """2. GET /users/1 — получить пользователя."""

    def test_common_checks(self, user_response):
        check_common(user_response)

    def test_status_200(self, user_response):
        assert user_response.status_code == 200

    def test_json_schema(self, user_response):
        validate(instance=user_response.json(), schema=USER_SCHEMA)

    def test_id_matches(self, user_response):
        assert user_response.json()["id"] == USER_ID

    def test_field_values(self, user_response):
        user = user_response.json()
        assert user["name"] == "Leanne Graham"
        assert user["username"] == "Bret"
        assert user["email"] == "Sincere@april.biz"
        assert user["address"]["city"] == "Gwenborough"
        assert user["company"]["name"] == "Romaguera-Crona"

    def test_email_format(self, user_response):
        assert re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", user_response.json()["email"])


class TestGetMissingUser:
    """3. GET /users/9999 — несуществующий пользователь (негативный)."""

    def test_common_checks(self, missing_response):
        check_common(missing_response)

    def test_status_404(self, missing_response):
        assert missing_response.status_code == 404

    def test_empty_body(self, missing_response):
        assert missing_response.json() == {}


class TestCreateUser:
    """4. POST /users — создать пользователя; 5. GET созданного пользователя."""

    def test_common_checks(self, created_response):
        check_common(created_response)

    def test_status_201(self, created_response):
        assert created_response.status_code == 201

    def test_new_id_assigned(self, created_response):
        new_id = created_response.json()["id"]
        assert isinstance(new_id, int)
        assert new_id > 10  # в базе уже есть пользователи 1–10

    def test_response_contains_sent_data(self, created_response):
        created = created_response.json()
        assert created["name"] == NEW_USER["name"]
        assert created["username"] == NEW_USER["username"]
        assert created["email"] == NEW_USER["email"]
        assert created["address"]["city"] == NEW_USER["address"]["city"]

    def test_created_user_not_persisted(self, created_response, api, base_url):
        # JSONPlaceholder только имитирует создание: пользователь не сохраняется
        new_id = created_response.json()["id"]
        check = api.get(f"{base_url}/users/{new_id}")
        assert check.status_code == 404


class TestUpdateUser:
    """6. PUT /users/1 — обновить пользователя."""

    def test_common_checks(self, updated_response):
        check_common(updated_response)

    def test_status_200(self, updated_response):
        assert updated_response.status_code == 200

    def test_id_unchanged(self, updated_response):
        assert updated_response.json()["id"] == USER_ID

    def test_fields_updated(self, updated_response):
        updated = updated_response.json()
        assert updated["name"] == UPDATED_USER["name"]
        assert updated["email"] == UPDATED_USER["email"]
        assert updated["phone"] == UPDATED_USER["phone"]

    def test_put_replaces_whole_object(self, updated_response):
        updated = updated_response.json()
        assert "address" not in updated
        assert "company" not in updated
