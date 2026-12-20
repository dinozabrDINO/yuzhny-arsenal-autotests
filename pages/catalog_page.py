"""Страница «Каталог»."""

from __future__ import annotations

from .base_page import BasePage


class CatalogPage(BasePage):
    PATH = "/catalog"

    def is_loaded(self) -> bool:
        self.wait_body_contains("Каталог")
        return True
