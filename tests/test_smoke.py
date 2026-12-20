"""Минимальный smoke-тест инфраструктуры.

Первый автотест привязан к кейсу YA-001 из QA полигона.
Остальные кейсы из testcases/yuzhny-arsenal-testcases.json
покрываются по плану из README.md.
"""

import pytest

from pages.home_page import HomePage


@pytest.mark.ui
@pytest.mark.live
@pytest.mark.case("YA-001")
def test_home_page_opens(driver, base_url):
    home = HomePage(driver, base_url).open()
    assert home.is_loaded(), "Главная страница не загрузилась"
