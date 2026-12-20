"""Модалка авторизации и VK ID.

Методы намеренно небольшие: селекторы уточняются по мере написания
автотестов. Пароли и VK-креды не хранятся в Page Object.
"""

from __future__ import annotations

from selenium.webdriver.common.keys import Keys

from .base_page import BasePage


class AuthModal(BasePage):
    MODAL = "//*[contains(@class, 'modal')]"
    VK_BUTTON = "//button[contains(normalize-space(.), 'Войти через VK ID')]"
    LOGIN_BUTTON = "//button[contains(normalize-space(.), 'ВОЙТИ')]"

    def is_opened(self) -> bool:
        return self.wait.until(lambda d: bool(d.find_elements("xpath", self.MODAL)))

    def close_with_escape(self):
        self.driver.find_element("tag name", "body").send_keys(Keys.ESCAPE)
        return self
