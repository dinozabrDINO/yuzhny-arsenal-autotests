"""Главная страница."""

from __future__ import annotations

from .base_page import BasePage


class HomePage(BasePage):
    PATH = "/"
    CATALOG_LINK = "//a[contains(normalize-space(.), 'В каталог')]"

    def is_loaded(self) -> bool:
        self.wait_body_contains("ЮЖНЫЙ")
        return True

    def open_catalog(self):
        self.click(self.CATALOG_LINK)
        return self
