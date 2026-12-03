import os
import allure
import pytest
from playwright.sync_api import expect


@allure.epic("Тестирование UI")
@allure.feature("Вход")
@pytest.mark.ui
class TestLogin:
    @allure.title("Успешный вход зарегистрированного пользователя")
    def test_login(self, login_page, page):
        login_page.login(os.environ["CINESCOPE_EMAIL"], os.environ["CINESCOPE_PASSWORD"])

        expect(page).to_have_url(login_page.home_url, timeout=10000)
        expect(page.locator("[data-rht-toaster]")).to_have_text("Вы вошли в аккаунт")
