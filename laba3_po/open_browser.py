"""Задание 2: скрипт открывает браузер, загружает страницу и закрывает браузер."""

import time

from browser import LOGIN_URL, create_driver, start_server


def main():
    server = start_server()                # локальный сервер со страницей входа
    driver = create_driver()               # 1. инициализация браузера
    try:
        driver.get(LOGIN_URL)              # 2. открытие страницы
        print("Открыта страница:", driver.title)
        print("Адрес:", driver.current_url)
        time.sleep(3)                      # пауза, чтобы увидеть окно браузера
    finally:
        driver.quit()                      # 3. закрытие браузера
        server.shutdown()
        print("Браузер закрыт")


if __name__ == "__main__":
    main()
