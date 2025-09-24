from playwright.sync_api import Page, expect


class My_orders:
    def __init__(self, page: Page):
        self.page = page
        self.active_list_button = page.get_by_text("Активный")
        self.waiting_list_button = page.get_by_text("Ожидание")
        self.orders_list_button = page.get_by_text("Объявление")
        self.finished_list_button = page.get_by_text("Завершено")
        self.cancelled_list_button = page.get_by_text("Отменено")
        self.chat_button = page.get_by_role('button', name='Чат').last
        self.finish_button = page.get_by_role('button', name='Завершить').nth(0)
        self.active_list_cancel_button = page.get_by_role('button', name='Отмена')
        self.active_list_info_button = page.get_by_role('button', name='Детали')
        self.finishing_textarea = page.get_by_placeholder('Описание').nth(1)
        self.stars = page.locator("div.flex.items-center.gap-1 div.cursor-pointer svg").nth(9)
        self.finishing_modal_cancel = page.get_by_role('button', name='Отмена')
        self.finishing_modal_accept = page.get_by_role('button', name='Ок')
        self.create_order = page.get_by_role('button', name='Создать заказ')
        self.chat_list = page.locator('#chatList')

    def goto_chat(self):
        self.chat_button.click()

    def send_message(self, user, message):
        self.chat_list.get_by_text(user).click()
        self.page.keyboard.type(text=message)
        self.page.keyboard.press('Enter')

    def goto_active_list(self):
        self.active_list_button.click()

    def goto_waiting(self):
        self.waiting_list_button.click()

    def goto_order_list(self):
        self.orders_list_button.click()

    def finishing_with_sitter(self, message):
        self.finish_button.click()
        self.finishing_textarea.fill(message)
        self.page.wait_for_timeout(3000)
        self.stars.click()
        self.finishing_modal_accept.click()
