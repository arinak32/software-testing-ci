"""Автотесты страницы логина (задание 3)."""

from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

import locators
from browser import LOGIN_URL, PROFILE_URL

VALID_USERNAME = "student"
VALID_PASSWORD = "Qwerty123"
TIMEOUT = 10  # сколько секунд ждать появления элемента


def login(driver, username, password):
    """Открывает страницу входа, вводит логин и пароль и нажимает «Войти»."""
    driver.get(LOGIN_URL)
    driver.find_element(*locators.USERNAME_INPUT).send_keys(username)
    driver.find_element(*locators.PASSWORD_INPUT).send_keys(password)
    driver.find_element(*locators.LOGIN_BUTTON).click()


def test_valid_login(driver):
    """Вход с валидными данными: появляется кнопка «Выйти» (Logout)."""
    login(driver, VALID_USERNAME, VALID_PASSWORD)

    logout = WebDriverWait(driver, TIMEOUT).until(
        EC.visibility_of_element_located(locators.LOGOUT_BUTTON)
    )

    assert logout.text == "Выйти"
    assert driver.current_url.endswith("profile.html")
    welcome = driver.find_element(*locators.WELCOME_MESSAGE)
    assert welcome.text == f"Добро пожаловать, {VALID_USERNAME}!"


def test_invalid_password(driver):
    """Неверный пароль: остаёмся на странице входа, видим сообщение об ошибке."""
    login(driver, VALID_USERNAME, "wrong_password")

    WebDriverWait(driver, TIMEOUT).until(
        EC.text_to_be_present_in_element(locators.ERROR_MESSAGE, "Неверный")
    )

    assert driver.find_element(*locators.ERROR_MESSAGE).text == "Неверный логин или пароль"
    assert driver.current_url.endswith("index.html")
    assert len(driver.find_elements(*locators.LOGOUT_BUTTON)) == 0


def test_empty_fields(driver):
    """Пустые поля: выводится просьба ввести логин и пароль."""
    login(driver, "", "")

    message = driver.find_element(*locators.ERROR_MESSAGE).text
    assert message == "Введите логин и пароль"
    assert driver.current_url.endswith("index.html")


def test_logout(driver):
    """После нажатия «Выйти» открывается страница входа."""
    login(driver, VALID_USERNAME, VALID_PASSWORD)
    WebDriverWait(driver, TIMEOUT).until(
        EC.element_to_be_clickable(locators.LOGOUT_BUTTON)
    ).click()

    WebDriverWait(driver, TIMEOUT).until(EC.url_contains("index.html"))
    assert driver.find_element(*locators.LOGIN_BUTTON).is_displayed()


def test_profile_requires_login(driver):
    """Без входа личный кабинет недоступен: перенаправление на страницу логина."""
    driver.get(PROFILE_URL)

    WebDriverWait(driver, TIMEOUT).until(EC.url_contains("index.html"))
    assert driver.title == "Вход в систему"
