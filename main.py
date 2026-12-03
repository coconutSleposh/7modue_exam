import time
import pytest
from playwright.sync_api import sync_playwright
from playwright.sync_api import expect
from pathlib import Path
from datetime import datetime

DEFAULT_UI_TIMEOUT = 30000  # Пример значения таймаута

@pytest.fixture(scope="session")  # Браузер запускается один раз для всей сессии
def browser(playwright):
    browser = playwright.chromium.launch(headless=False)  # headless=True для CI/CD, headless=False для локальной разработки
    yield browser  # yield возвращает значение фикстуры, выполнение теста продолжится после yield
    browser.close()  # Браузер закрывается после завершения всех тестов

@pytest.fixture(scope="function")  # Контекст создается для каждого теста
def context(browser):
    context = browser.new_context()
    context.tracing.start(screenshots=True, snapshots=True, sources=True)  # Трассировка для отладки
    context.set_default_timeout(DEFAULT_UI_TIMEOUT)  # Установка таймаута по умолчанию
    yield context  # yield возвращает значение фикстуры, выполнение теста продолжится после yield
    context.close()  # Контекст закрывается после завершения теста

@pytest.fixture(scope="function")  # Страница создается для каждого теста
def page(context):
    page = context.new_page()
    yield page  # yield возвращает значение фикстуры, выполнение теста продолжится после yield
    page.close()  # Страница закрывается после завершения теста



# def test_some_entities(page):
#     page.goto('https://demoqa.com')
#     time.sleep(10)


from playwright.sync_api import Page
from random import randint
import time

# def test_registration(page: Page):
#     page.goto("https://dev-cinescope.coconutqa.ru/register")
#
#     username_locator = '[data-qa-id="register_full_name_input"]'
#     email_locator = '[data-qa-id="register_email_input"]'
#     password_locator = '[data-qa-id="register_password_input"]'
#     repeat_password_locator = '[data-qa-id="register_password_repeat_input"]'
#
#     user_email = f"test{randint(9999, 99999)}@email.qa"
#
#     page.fill(username_locator, "Ждмышенко Валерий Альбертович")
#     page.fill(email_locator, user_email)
#     page.fill(password_locator, "qwerty123Q")
#     page.fill(repeat_password_locator, "qwerty123Q")
#
#     submit_button = page.locator('[data-qa-id="register_submit_button"]')
#
#     expect(submit_button).to_be_enabled()
#
#
#
#     page.click('[data-qa-id="register_submit_button"]')
#
#     expect(page.get_by_text("Подтвердите свою почту")).to_be_visible()


def test_rashirenie():
    from playwright.sync_api import Playwright, sync_playwright, expect

    def run(playwright: Playwright) -> None:
        browser = playwright.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        page.goto("https://demoqa.com/")
        page.get_by_role("link", name="Elements").click()
        expect(page.locator("#root")).to_contain_text("Please select an item from left to start practice.")
        page.get_by_role("listitem").filter(has_text="Text Box").click()
        page.get_by_role("link", name="Text Box").click()
        page.get_by_role("textbox", name="Full Name").click()
        page.get_by_role("textbox", name="Full Name").fill("ФЫВ")
        page.get_by_role("textbox", name="Full Name").press("Tab")
        page.get_by_role("textbox", name="name@example.com").fill("asd@sad.as")
        page.get_by_role("textbox", name="name@example.com").press("Tab")
        page.get_by_role("textbox", name="Current Address").fill("AAAAQWE")
        page.locator("#permanentAddress").click()
        page.locator("#permanentAddress").fill("QQQASD")
        page.get_by_role("button", name="Submit").click()

        expect(page.locator('#email')).to_contain_text('Email:asd@sad.as')

        # ---------------------
        context.close()
        browser.close()

    with sync_playwright() as playwright:
        run(playwright)


