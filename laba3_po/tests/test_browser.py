"""Тест к заданию 2: браузер запускается, открывает страницу и закрывается."""

from browser import LOGIN_URL


def test_open_login_page(driver):
    driver.get(LOGIN_URL)

    assert driver.title == "Вход в систему"
    assert driver.current_url == LOGIN_URL
