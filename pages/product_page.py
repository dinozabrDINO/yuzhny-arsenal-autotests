"""PDP — карточка товара."""

from __future__ import annotations

from .base_page import BasePage


class ProductPage(BasePage):
    ADD_TO_CART = "//button[contains(normalize-space(.), 'В корзину')]"

    def add_to_cart(self):
        self.click(self.ADD_TO_CART)
        return self
