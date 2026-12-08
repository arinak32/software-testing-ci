"""Негативные автотесты формы обратной связи."""

import pytest

from test_data import make_data


@pytest.mark.parametrize(
    "field, changes, expected_error",
    [
        ("name", {"name": ""}, "Введите имя"),
        ("email", {"email": ""}, "Введите email"),
        ("topic", {"topic": ""}, "Выберите тему обращения"),
        ("message", {"message": ""}, "Введите сообщение"),
        ("agree", {"agree": False}, "Необходимо согласие на обработку данных"),
    ],
    ids=["empty_name", "empty_email", "no_topic", "empty_message", "no_agreement"],
)
def test_required_field_empty(contact_page, field, changes, expected_error):
    """Задание 3: одно обязательное поле пустое — ошибка под этим полем."""
    contact_page.fill_form(make_data(**changes)).submit()

    assert contact_page.get_error(field) == expected_error
    assert contact_page.get_all_errors() == {field: expected_error}
    assert not contact_page.is_success_shown()


@pytest.mark.parametrize(
    "field, changes, expected_error",
    [
        ("name", {"name": "А"}, "Имя должно содержать от 2 до 50 символов"),
        ("name", {"name": "Анна2"}, "Имя может содержать только буквы, пробел и дефис"),
        ("email", {"email": "anna@mail"}, "Некорректный формат email"),
        ("phone", {"phone": "12345"},
         "Телефон должен быть в формате +7XXXXXXXXXX или 8XXXXXXXXXX"),
        ("message", {"message": "Коротко"},
         "Сообщение должно содержать от 10 до 1000 символов"),
    ],
    ids=["short_name", "name_with_digit", "bad_email", "bad_phone", "short_message"],
)
def test_invalid_value(contact_page, field, changes, expected_error):
    """Поле заполнено, но значение некорректно — ошибка под этим полем."""
    contact_page.fill_form(make_data(**changes)).submit()

    assert contact_page.get_error(field) == expected_error
    assert not contact_page.is_success_shown()


def test_empty_form(contact_page):
    """Пустая форма: ошибки у всех обязательных полей, у телефона ошибки нет."""
    contact_page.submit()
    contact_page.get_error("name")  # дождаться появления ошибок

    assert contact_page.get_all_errors() == {
        "name": "Введите имя",
        "email": "Введите email",
        "topic": "Выберите тему обращения",
        "message": "Введите сообщение",
        "agree": "Необходимо согласие на обработку данных",
    }
    assert not contact_page.is_success_shown()


def test_several_invalid_fields(contact_page):
    """Несколько полей с ошибками: сообщение выводится под каждым из них."""
    data = make_data(name="А", email="anna@mail", phone="12345", message="Коротко")
    contact_page.fill_form(data).submit()
    contact_page.get_error("name")  # дождаться появления ошибок

    assert set(contact_page.get_all_errors()) == {"name", "email", "phone", "message"}
    assert not contact_page.is_success_shown()
