"""Создание браузера (WebDriver) для автотестов.

Тесты запускают браузер на движке Chromium через ChromeDriver.
Если на компьютере установлен Comet, используется он, иначе — Google Chrome.
Драйвер нужной версии скачивает библиотека webdriver-manager.
Тестируемый сайт раздаётся локальным веб-сервером (браузер Comet
не открывает файлы по адресу file://).
"""

import os
import plistlib
import re
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread

from selenium import webdriver
from selenium.common.exceptions import SessionNotCreatedException
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

# Путь к программе браузера Comet на macOS
COMET_PATH = "/Applications/Comet.app/Contents/MacOS/Comet"

# Папка с тестируемыми страницами и адреса страниц на локальном сервере
SITE_DIR = Path(__file__).resolve().parent / "site"
PORT = 8765
BASE_URL = f"http://127.0.0.1:{PORT}"
LOGIN_URL = f"{BASE_URL}/index.html"
PROFILE_URL = f"{BASE_URL}/profile.html"


class QuietHandler(SimpleHTTPRequestHandler):
    """Обработчик запросов, который не печатает каждый запрос в консоль."""

    def log_message(self, format, *args):
        pass


def start_server():
    """Запускает локальный веб-сервер с папкой site в фоновом потоке."""
    handler = partial(QuietHandler, directory=str(SITE_DIR))
    server = ThreadingHTTPServer(("127.0.0.1", PORT), handler)
    Thread(target=server.serve_forever, daemon=True).start()
    return server


def get_browser_path():
    """Возвращает путь к браузеру или None (тогда используется Google Chrome)."""
    custom_path = os.environ.get("BROWSER_PATH")  # можно указать свой браузер
    if custom_path:
        return custom_path
    if os.path.exists(COMET_PATH):
        return COMET_PATH
    return None


def get_browser_version(browser_path):
    """Определяет версию браузера по файлу Info.plist приложения (macOS)."""
    if browser_path is None:
        return None
    plist_path = Path(browser_path).parents[1] / "Info.plist"
    if not plist_path.exists():
        return None
    with open(plist_path, "rb") as file:
        info = plistlib.load(file)
    return info.get("CFBundleShortVersionString")


def install_driver(version):
    """Скачивает ChromeDriver для указанной версии браузера и возвращает путь к нему."""
    custom_driver = os.environ.get("DRIVER_PATH")  # можно указать готовый драйвер
    if custom_driver:
        return custom_driver
    return ChromeDriverManager(driver_version=version).install()


def create_driver():
    """Создаёт и возвращает объект WebDriver."""
    options = Options()
    options.add_argument("--window-size=1200,900")
    options.add_argument("--no-first-run")
    options.add_argument("--no-default-browser-check")
    if os.environ.get("HEADLESS") == "1":  # запуск без окна
        options.add_argument("--headless=new")

    browser_path = get_browser_path()
    if browser_path:
        options.binary_location = browser_path

    version = get_browser_version(browser_path)
    try:
        driver_path = install_driver(version)
    except Exception:
        # Для такой версии драйвера нет — берём последнюю стабильную версию
        driver_path = install_driver(None)

    try:
        return webdriver.Chrome(service=Service(driver_path), options=options)
    except SessionNotCreatedException as error:
        # Версия драйвера не подошла: берём точную версию браузера из текста ошибки
        match = re.search(r"Current browser version is ([\d.]+)", str(error))
        if not match:
            raise
        service = Service(install_driver(match.group(1)))
        return webdriver.Chrome(service=service, options=options)
