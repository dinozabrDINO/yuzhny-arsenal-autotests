"""Конфигурация проекта. Секреты читаются только из окружения/.env."""

from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[1]
load_dotenv(ROOT / ".env")


def _bool(name: str, default: bool) -> bool:
    value = os.getenv(name)
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


BASE_URL = os.getenv("BASE_URL", "https://xn--80aaocppjdzk0i7a.xn--p1ai").rstrip("/")
QA_POLYGON_URL = os.getenv(
    "QA_POLYGON_URL", "https://dinozabrdino.github.io/yuzhny-arsenal/"
).rstrip("/")
BROWSER = os.getenv("BROWSER", "chrome").strip().lower()
HEADLESS = _bool("HEADLESS", True)
TIMEOUT = int(os.getenv("TIMEOUT", "15"))

# Значения никогда не логируются и не попадают в отчёты.
VK_LOGIN = os.getenv("VK_LOGIN", "").strip()
VK_PASSWORD = os.getenv("VK_PASSWORD", "")
USER_A_LOGIN = os.getenv("USER_A_LOGIN", "").strip()
USER_A_PASSWORD = os.getenv("USER_A_PASSWORD", "")
USER_B_LOGIN = os.getenv("USER_B_LOGIN", "").strip()
USER_B_PASSWORD = os.getenv("USER_B_PASSWORD", "")


def vk_credentials_configured() -> bool:
    return bool(VK_LOGIN and VK_PASSWORD)


def user_isolation_configured() -> bool:
    return bool(
        USER_A_LOGIN
        and USER_A_PASSWORD
        and USER_B_LOGIN
        and USER_B_PASSWORD
    )


def mask(value: str, visible: int = 2) -> str:
    """Маскирует секрет для безопасного вывода в лог/отчёт."""
    if not value:
        return "***"
    return value[:visible] + "*" * max(0, len(value) - visible)
