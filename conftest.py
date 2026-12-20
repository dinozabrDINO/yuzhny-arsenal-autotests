"""Общие фикстуры и генерация report.json для QA полигона."""

from __future__ import annotations

import pytest

from support import config as settings
from support.api_client import ArsenalApi
from support.driver_factory import create_driver
from support.reporting import record_case_result, write_report


def pytest_configure(config):
    (config.rootpath / "reports").mkdir(exist_ok=True)
    (config.rootpath / "screenshots").mkdir(exist_ok=True)


@pytest.fixture(scope="session")
def base_url() -> str:
    return settings.BASE_URL


@pytest.fixture(scope="session")
def qa_polygon_url() -> str:
    return settings.QA_POLYGON_URL


@pytest.fixture(scope="session")
def api_client() -> ArsenalApi:
    return ArsenalApi(settings.BASE_URL, settings.TIMEOUT)


@pytest.fixture(scope="function")
def driver():
    instance = create_driver()
    try:
        yield instance
    finally:
        instance.quit()


@pytest.fixture(scope="session")
def vk_credentials():
    if not settings.vk_credentials_configured():
        pytest.skip("VK_LOGIN и VK_PASSWORD не заданы в .env")
    return {"login": config.VK_LOGIN, "password": config.VK_PASSWORD}


def pytest_collection_modifyitems(config, items):
    if settings.vk_credentials_configured():
        return
    skip_vk = pytest.mark.skip(reason="VK_LOGIN и VK_PASSWORD не заданы в .env")
    for item in items:
        if item.get_closest_marker("vk"):
            item.add_marker(skip_vk)


def _report_status(report) -> str:
    if report.failed:
        return "Failed"
    if report.skipped:
        return "Blocked"
    return "Passed"


def _report_comment(item, report) -> str:
    title = item.name
    if report.failed:
        detail = (report.longreprtext or "").strip()
        if len(detail) > 2000:
            detail = detail[:2000] + "…"
        return (
            f"Шаг 1: Выполнить автотест «{title}» — Failed\n\n"
            f"Ошибка:\n{detail}\n\n"
            "Итог: Failed"
        )
    if report.skipped:
        reason = ""
        try:
            reason = str(report.longrepr[2])
        except Exception:
            reason = "Автотест пропущен"
        return (
            f"Шаг 1: Выполнить автотест «{title}» — Blocked\n\n"
            f"Причина: {reason}\n\n"
            "Итог: Blocked"
        )
    return (
        f"Шаг 1: Выполнить автотест «{title}» — Passed\n\n"
        "Итог: Passed"
    )


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    marker = item.get_closest_marker("case")
    if not marker or not marker.args:
        return
    if report.when == "call" or (report.when == "setup" and (report.failed or report.skipped)):
        record_case_result(
            str(marker.args[0]),
            _report_status(report),
            _report_comment(item, report),
        )


def pytest_sessionfinish(session, exitstatus):
    write_report()
