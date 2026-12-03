import os
from time import sleep
import re
from playwright.sync_api import Page, expect

def test_response(page: Page):

    page.route(re.compile('login/?_xfResponseType=json&_xfWithData=1&_xfRequestUri=%2F&_xfToken=1796146773%2Cec6da391c6e35a351ad9a14d06cf2ad0'), )
    page.goto('https://ne-kurim.ru/')
    page.get_by_role(role='link', name='Вход').click()
    page.locator('input[name="login"]').fill(os.environ["NEKURIM_LOGIN"])
    page.locator('input[name="password"]').fill(os.environ["NEKURIM_PASSWORD"])
    page.get_by_role(role='button', name='Войти').click()
    sleep(10)
