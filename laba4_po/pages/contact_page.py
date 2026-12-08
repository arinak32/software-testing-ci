"""Page Object страницы «Обратная связь» (contact.html).

Класс хранит локаторы элементов формы и методы для работы с ней.
Тесты обращаются к форме только через эти методы и не знают,
как устроена разметка страницы.
"""

from selenium.webdriver.common.by import By

from browser import CONTACT_URL
from pages.base_page import BasePage


class ContactPage(BasePage):
    URL = CONTACT_URL

    # Локаторы (стабильные: id)
    NAME = (By.ID, "name")
    EMAIL = (By.ID, "email")
    PHONE = (By.ID, "phone")
    TOPIC = (By.ID, "topic")
    MESSAGE = (By.ID, "message")
    AGREE = (By.ID, "agree")
    SUBMIT = (By.ID, "submitButton")
    SUCCESS = (By.ID, "successMessage")

    FIELDS = ("name", "email", "phone", "topic", "message", "agree")

    @staticmethod
    def error_locator(field):
        """Локатор сообщения об ошибке под полем: nameError, emailError и т. д."""
        return (By.ID, f"{field}Error")

    # --- Действия с полями ---

    def enter_name(self, name):
        self.type(self.NAME, name)

    def enter_email(self, email):
        self.type(self.EMAIL, email)

    def enter_phone(self, phone):
        self.type(self.PHONE, phone)

    def choose_topic(self, topic):
        self.select_by_text(self.TOPIC, topic)

    def enter_message(self, message):
        self.type(self.MESSAGE, message)

    def set_agreement(self, agree):
        self.set_checkbox(self.AGREE, agree)

    def fill_form(self, data):
        """Заполняет форму данными из словаря.

        Ключи: name, email, phone, topic, message, agree.
        Пустая строка или None в поле topic означает «тема не выбрана».
        """
        self.enter_name(data["name"])
        self.enter_email(data["email"])
        self.enter_phone(data["phone"])
        if data["topic"]:
            self.choose_topic(data["topic"])
        self.enter_message(data["message"])
        self.set_agreement(data["agree"])
        return self

    def submit(self):
        self.click(self.SUBMIT)
        return self

    # --- Получение результата ---

    def get_success_message(self):
        """Ждёт и возвращает текст сообщения об успешной отправке."""
        return self.wait_text(self.SUCCESS)

    def get_error(self, field):
        """Ждёт и возвращает текст ошибки под указанным полем."""
        return self.wait_text(self.error_locator(field))

    def get_all_errors(self):
        """Возвращает словарь {поле: текст ошибки} только для полей с ошибкой."""
        errors = {}
        for field in self.FIELDS:
            text = self.get_text(self.error_locator(field))
            if text:
                errors[field] = text
        return errors

    def is_success_shown(self):
        return self.get_text(self.SUCCESS) != ""
