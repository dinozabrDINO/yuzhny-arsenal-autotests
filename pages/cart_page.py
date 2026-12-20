"""Корзина."""

from __future__ import annotations

from .base_page import BasePage


class CartPage(BasePage):
    PATH = "/cart"

    def is_loaded(self) -> bool:
        self.wait_body_contains("Корзина")
        return True
