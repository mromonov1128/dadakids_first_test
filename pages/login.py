import pytest
from playwright.sync_api import Page


class Login:
    def __init__(self, page: Page):
        self.page = page
        self.email = page.locator('#email')
        self.password = page.locator('#password')
        self.submit_button = page.locator('button.btn-primary.w-full')
        self.google = page.locator('div.cursor-pointer').nth(1)
        self.sber = page.locator('a.cursor-pointer').nth(1)
        self.forgot_password = page.get_by_role('link', name='Забыли пароль?')
        self.register_or_login = page.locator('span.text-primary')
        self.mail_forgetpassword = page.locator('#mail')
        self.code0 = page.locator('#code-0')
        self.code1 = page.locator('#code-1')
        self.code2 = page.locator('#code-2')
        self.code3 = page.locator('#code-3')

    def autentifikatsiya(self, username, password):
        self.email.fill(username)
        self.password.fill(password)
        self.submit_button.click()

    def forget_password(self):
        self.forgot_password.click()

    def fill_forget_password(self, email):
        self.mail_forgetpassword.fill(email)
        self.submit_button.click()

    def fill_code_forget_password(self, code):
        self.code0.fill(code)
        self.code0.fill(code)
        self.code0.fill(code)
        self.code0.fill(code)
        self.submit_button.click()



