from playwright.sync_api import Page


class HomePage:
    def __init__(self, page: Page):
        self.page = page
        self.cookie = page.get_by_role('button', name='Принять')
        self.question1 = page.get_by_role('button', name='Да')
        self.question2 = page.get_by_role('button', name='Да')
        self.spetsialist_link = page.get_by_role('button', name='Найти специалиста')
        self.find_job = page.get_by_role('button', name='Найти работу')
        self.information_page = page.get_by_role('button', name='Узнать больше')
        self.detali_nyanya = page.get_by_role('button', name='Детали')
        self.all_nyanya = page.get_by_role('button', name='Все специалисты')
        self.appstore = page.get_by_role('button', name='App Store')
        self.googleplay = page.get_by_role('button', name='Google Play')
        self.home_link = page.locator("div.flex-col a[href='/']")
        self.specialists_link_footer = page.locator("div.flex-col a[href='/specialists']").nth(2)
        self.orders_link = page.locator("div.flex-col a[href='/profile/orders']")
        self.about_link = page.locator("div.flex-col a[href='/about-us']")

    def accept_cookies(self):
        self.cookie.click()
        self.question1.click()
        self.page.wait_for_timeout(1000)
        self.question2.click()


class Navbar:
    def __init__(self, page: Page):
        self.page = page
        self.home_link = page.locator("div.items-center a[href='/']")
        self.specialists_link = page.locator("div.items-center a[href='/specialists']")
        self.orders_link = page.locator("div.items-center a[href='/profile/orders']")
        self.about_link = page.locator("div.items-center a[href='/about-us']")
        self.signin = page.get_by_role('button', name='Войти')
        self.signup = page.get_by_role('button', name='Регистрация')
        self.user_photo = page.get_by_role('button', name='')

    def goto_sign_in(self):
        self.home_link.click()
        self.signin.click()

    def goto_sign_up(self):
        self.home_link.click()
        self.signup.click()

    def goto_main_page(self):
        self.home_link.click()

    def goto_spetsialist(self):
        self.specialists_link.click()

    def goto_my_orders(self):
        self.orders_link.click()