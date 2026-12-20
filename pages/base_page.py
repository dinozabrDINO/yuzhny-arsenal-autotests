"""Базовый Page Object."""

from __future__ import annotations

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    PATH = "/"

    def __init__(self, driver: WebDriver, base_url: str, timeout: int = 15) -> None:
        self.driver = driver
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.wait = WebDriverWait(driver, timeout)

    def open(self, path: str | None = None):
        self.driver.get(self.base_url + (self.PATH if path is None else path))
        self._accept_local_security_warning()
        return self

    def _accept_local_security_warning(self) -> None:
        """Обходит локальное предупреждение Kaspersky о сертификате.

        На рабочих станциях с Kaspersky Endpoint Security браузер может
        показывать промежуточную страницу «недоверенный сертификат».
        Это не страница магазина; для тестового прогона нажимаем
        «Я понимаю риск, но хочу продолжить», если такая страница есть.
        """
        try:
            if "Kaspersky Endpoint Security" in (self.driver.title or ""):
                links = self.driver.find_elements(By.CSS_SELECTOR, "a.ignorelink")
                if links:
                    links[0].click()
        except Exception:
            # Предупреждение могло исчезнуть между проверкой и кликом.
            pass

    def find(self, xpath: str):
        return self.driver.find_element(By.XPATH, xpath)

    def click(self, xpath: str):
        element = self.wait.until(EC.element_to_be_clickable((By.XPATH, xpath)))
        element.click()
        return self

    def text_of(self, xpath: str) -> str:
        return self.wait.until(EC.visibility_of_element_located((By.XPATH, xpath))).text.strip()

    def body_text(self) -> str:
        return self.driver.find_element(By.TAG_NAME, "body").text

    def wait_body_contains(self, value: str) -> bool:
        self.wait.until(
            lambda driver: value.casefold()
            in driver.find_element(By.TAG_NAME, "body").text.casefold()
        )
        return True
