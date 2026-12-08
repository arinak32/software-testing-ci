"""Локаторы элементов страниц.

Используются только стабильные селекторы: id и name.
Они заданы разработчиком явно и не зависят от текста, оформления
и положения элемента на странице.
"""

from selenium.webdriver.common.by import By

# Страница входа (index.html)
USERNAME_INPUT = (By.ID, "username")
PASSWORD_INPUT = (By.ID, "password")
REMEMBER_CHECKBOX = (By.NAME, "remember")
LOGIN_BUTTON = (By.ID, "loginButton")
ERROR_MESSAGE = (By.ID, "errorMessage")

# Личный кабинет (profile.html)
LOGOUT_BUTTON = (By.ID, "logout")
WELCOME_MESSAGE = (By.ID, "welcomeMessage")
