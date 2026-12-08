"""Позитивные автотесты формы обратной связи."""

import pytest

from test_data import VALID_DATA, make_data


def test_send_all_fields_valid(contact_page):
    """Задание 2: все поля заполнены валидными данными — форма отправлена."""
    contact_page.fill_form(VALID_DATA).submit()

    message = contact_page.get_success_message()

    assert message == (
        "Спасибо, Анна! Ваше сообщение отправлено. Ответ придёт на anna@mail.ru."
    )
    assert contact_page.get_all_errors() == {}
    # после отправки форма очищается
    assert contact_page.find(contact_page.NAME).get_attribute("value") == ""


@pytest.mark.parametrize(
    "changes",
    [
        {"phone": ""},                                   # необязательное поле пустое
        {"phone": "8 (900) 123-45-67"},                  # телефон с пробелами и скобками
        {"name": "Анна-Мария", "topic": "Вопрос"},       # двойное имя
        {"name": "Ян", "message": "Ровно 10 с"},         # граничные значения: 2 и 10 символов
    ],
    ids=["no_phone", "phone_with_format", "double_name", "min_lengths"],
)
def test_send_other_valid_combinations(contact_page, changes):
    """Другие валидные комбинации из матрицы принятия решений."""
    data = make_data(**changes)
    contact_page.fill_form(data).submit()

    message = contact_page.get_success_message()

    assert message.startswith(f"Спасибо, {data['name']}!")
    assert contact_page.get_all_errors() == {}
