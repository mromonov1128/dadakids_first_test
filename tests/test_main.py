import pytest
from playwright.sync_api import Page
from pages.home import HomePage, Navbar
from pages.login import Login
from pages.my_orders import My_orders
from pages.creating_order import CreateOrderPage


@pytest.mark.parametrize('username, password',
                         [
                             ('lochinomonov02@gmail.com', 'Lochinomonov02@gmail.com'),
                             # ('mromonovlochinbek01@gmail.com','Mromonovlochinbek01@gmail.com')
                         ]
             )
def test_main_page(page: Page, username, password):
    page.goto('https://dadakids.ru/')
    homepage = HomePage(page)
    orders = My_orders(page)
    creating_order = CreateOrderPage(page)
    navbar = Navbar(page)
    login = Login(page)
    homepage.accept_cookies()
    if navbar.goto_sign_in():
        login.autentifikatsiya(username, password)
    else:
        print("Allaqachon ro'yhatdan o'tilgan")
    navbar.goto_my_orders()
    creating_order.create_order()
    orders.goto_order_list()
    # creating_order.delete_order(1)
    # creating_order.delete_order(1)
    # creating_order.delete_order(1)
    # orders.finishing_with_sitter(message='hamkorligimizdan hursandman, sizga kelajakda omad')
    navbar.goto_profile()
    navbar.goto_my_orders()
    orders.goto_chat()
    orders.send_message(user='Rodrigo123', message='Salom jigarim')
    page.wait_for_timeout(2000)

