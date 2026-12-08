"""Базовый класс Page Object.

Содержит общие действия, которые нужны на любой странице: открыть страницу,
найти элемент, кликнуть, ввести текст, прочитать текст. Все действия
выполняются через явные ожидания WebDriverWait.
"""

from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait


class BasePage:
    URL = None  # адрес страницы задаётся в классе-наследнике

    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self):
        """Открывает страницу по адресу URL."""
        self.driver.get(self.URL)
        return self

    @property
    def title(self):
        return self.driver.title

    def find(self, locator):
        """Ждёт, пока элемент появится на странице, и возвращает его."""
        return self.wait.until(EC.presence_of_element_located(locator))

    def click(self, locator):
        """Ждёт, пока элемент станет кликабельным, и нажимает на него."""
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type(self, locator, text):
        """Очищает поле и вводит в него текст."""
        element = self.find(locator)
        element.clear()
        element.send_keys(text)

    def select_by_text(self, locator, text):
        """Выбирает пункт выпадающего списка по видимому тексту."""
        Select(self.find(locator)).select_by_visible_text(text)

    def set_checkbox(self, locator, checked):
        """Ставит или снимает флажок."""
        checkbox = self.find(locator)
        if checkbox.is_selected() != checked:
            checkbox.click()

    def get_text(self, locator):
        """Возвращает текст элемента."""
        return self.find(locator).text

    def wait_text(self, locator):
        """Ждёт, пока у элемента появится непустой текст, и возвращает его."""
        self.wait.until(lambda driver: driver.find_element(*locator).text != "")
        return self.get_text(locator)

    def is_visible(self, locator):
        """Проверяет, что элемент есть на странице и виден."""
        elements = self.driver.find_elements(*locator)
        return len(elements) > 0 and elements[0].is_displayed()
