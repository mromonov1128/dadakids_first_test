from playwright.sync_api import Page
import pytest
from pages.login import Login


@pytest.mark.parametrize('username, password',
                         [
                             ('lochinomonov02@gmail.com', 'Lochinomonov02@gmail.com'),
                             # ('mromonovlochinbek01@gmail.com','Mromonovlochinbek01@gmail.com')
                         ]
                         )
def test_login(page: Page, username, password):
    login = Login(page)
    login.autentifikatsiya(username, password)
