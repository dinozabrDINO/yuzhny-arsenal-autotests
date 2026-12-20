"""HTTP-клиент для API сайта «Южный Арсенал»."""

from __future__ import annotations

import requests

from .config import BASE_URL, TIMEOUT


class ArsenalApi:
    def __init__(self, base_url: str = BASE_URL, timeout: int = TIMEOUT) -> None:
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update(
            {
                "Accept": "application/json, text/plain, */*",
                "User-Agent": "yuzhny-arsenal-autotests/1.0",
            }
        )

    def get(self, path: str, **kwargs) -> requests.Response:
        url = self.base_url + path
        kwargs.setdefault("timeout", self.timeout)
        return self.session.get(url, **kwargs)

    def get_cart(self) -> requests.Response:
        return self.get("/api/site/get_cart")

    def get_user(self) -> requests.Response:
        return self.get("/api/site/user")

    def get_catalog(self) -> requests.Response:
        return self.get("/catalog")
