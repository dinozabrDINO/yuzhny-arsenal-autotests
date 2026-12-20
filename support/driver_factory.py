"""Фабрика Selenium WebDriver."""

from __future__ import annotations

from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from .config import BROWSER, HEADLESS, TIMEOUT


def create_driver() -> webdriver.Chrome:
    if BROWSER not in {"chrome", "chromium"}:
        raise RuntimeError(
            f"Поддерживается Chrome/Chromium. Получено BROWSER={BROWSER!r}."
        )

    options = Options()
    if HEADLESS:
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1440,900")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--lang=ru-RU")
    # Локальный тестовый стенд: корпоративный антивирус может подменять
    # сертификат сайта. Для автоматизации принимаем тестовый сертификат;
    # на публичном прогоне это ограничение нужно учитывать отдельно.
    options.add_argument("--ignore-certificate-errors")
    options.add_argument("--ignore-ssl-errors")
    options.accept_insecure_certs = True
    options.add_experimental_option("excludeSwitches", ["enable-logging"])

    driver = webdriver.Chrome(options=options)
    driver.set_page_load_timeout(TIMEOUT + 15)
    driver.implicitly_wait(1)
    return driver
