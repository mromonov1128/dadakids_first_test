import re

from playwright.sync_api import Page


class CreateOrderPage:
    def __init__(self, page: Page):
        self.page = page
        # Buttons
        self.create_order_btn = page.get_by_role('button', name='Создать заказ')
        self.cancel_btn = page.get_by_role("button", name="Отмена")
        self.create_btn = page.get_by_role("button", name="Создать")

        # Date
        self.date_from = page.locator('input.dp__input').first
        self.first_data = page.get_by_role('gridcell').filter(has_text='24').first
        self.date_to = page.locator('input.dp__input').last
        self.second_data = page.get_by_role('gridcell').filter(has_text='30').first

        self.full_time_checkbox = page.locator('div.flex.gap-2 div.cursor-pointer').nth(1)

        # Time
        self.time_from = page.locator("[type='time']").nth(0)
        self.time_to = page.locator("[type='time']").nth(1)

        # Price
        self.price_min = page.get_by_placeholder("От").nth(1)
        self.price_max = page.get_by_placeholder("До").nth(1)
        self.contract_checkbox = page.locator('div.flex.gap-2 div.cursor-pointer').nth(1)
        self.no_live_checkbox = page.locator('div.flex.gap-2 div.cursor-pointer').nth(2)

        # Job description
        self.description_button = page.locator('.absolute.top-0')
        self.description_area = page.get_by_role("textbox", name="Описание работы", exact=True)
        self.description_accept = page.get_by_role('button', name='Сохранить')

        # Children
        self.add_child_btn = page.get_by_text("Добавить детей").nth(0)
        self.button_children = page.locator("div").filter(has_text=re.compile(r"^Nurulloh5$")).get_by_role("img")
        self.add_child = page.get_by_role('button', name='Добавить')
        self.close_modal_add_child = page.get_by_role('button', name='Закрыть')

        # map
        self.click_to_map_btn = page.get_by_text('Карта')
        self.click_to_map = page.locator("canvas")

        # Service
        self.add_service_btn = page.get_by_text('Добавить услугу')
        self.service1 = page.locator(
            "div.flex.justify-between:has-text('присмотр и общий уход за ребенком') >> div.cursor-pointer")
        self.service2 = page.locator(
            "div.flex.justify-between:has-text('приготовление еды ребенку') >> div.cursor-pointer")
        self.service3 = page.locator(
            "div.flex.justify-between:has-text('кормление ребенка и мытье детской посуды') >> div.cursor-pointer")
        self.service4 = page.locator(
            "div.flex.justify-between:has-text('проведение гигиенических процедур для ребенка') >> div.cursor-pointer")

        self.accept_services = page.get_by_role('button', name='Добавить')
        self.close_services = page.get_by_role('button', name='Закрыть')

        # requirements
        self.button_requirements = page.get_by_text('Не выбрано').nth(0)
        self.requirements1 = page.get_by_text('наличие рекомендаций')
        self.requirements2 = page.get_by_text('наличие опыта работы в детских учреждениях')
        self.requirements3 = page.get_by_text('наличие опыта работы в семье')
        self.requirements4 = page.get_by_text('наличие опыта работы няней')
        self.requirements5 = page.get_by_text('наличие опыта работы с грудничками (до года)')
        self.accept_requirements = page.get_by_role('button', name='Добавить')
        self.close_requirements = page.get_by_role('button', name='Закрыть')

        # languages
        self.add_languages = page.get_by_text('Не выбрано').nth(0)
        self.language1 = page.get_by_text('Азербайджанский')
        self.language2 = page.get_by_text('Амхарский')
        self.language3 = page.get_by_text('Английский')
        self.language4 = page.get_by_text('Арабский')
        self.accept_languages = page.get_by_role('button', name='Добавить')
        self.close_languages = page.get_by_role('button', name='Закрыть')

        self.delete_order_btn = page.get_by_role('button', name='Удалить')
        self.delete_order_accept = page.get_by_role('button', name='Ок').nth(0)

    def create_order(self):
        self.create_order_btn.click()
        self.fill_form()
        self.submit()

    def delete_order(self, number):
        self.delete_order_btn.nth(number - 1).click()
        self.delete_order_accept.click()

    def submit(self):
        self.create_btn.click()

    def fill_form(self):
        try:
            self.date_from.wait_for(timeout=3000)
            self.add_date()
            self.time_from.fill("08:00")
            self.time_to.fill("16:00")
            self.price_min.fill("15000")
            self.price_max.fill("45000")
            self.fill_description()
            self.contract_checkbox.click()
            self.no_live_checkbox.click()
            self.add_location()
            self.add_baby()
            self.add_requirements()
            self.add_services()

        except Exception as e:
            print('   Xatolik Yuz berdi', e)

    def add_date(self):
        self.date_from.click()
        self.first_data.click()
        self.date_to.click()
        self.second_data.click()
        print('data malumotlari qoshildi')

    def add_baby(self):
        self.add_child_btn.click()
        self.button_children.click()
        self.add_child.click()

    def add_requirements(self):
        self.button_requirements.click()
        self.requirements1.click()
        self.requirements2.click()
        self.requirements3.click()
        self.requirements4.click()
        self.accept_requirements.click()
        self.add_languages.click()
        self.language1.click()
        self.language2.click()
        self.language3.click()
        self.language4.click()
        self.accept_languages.click()

    def add_services(self):
        self.add_service_btn.click()
        self.service1.click()
        self.service2.click()
        self.service3.click()
        self.accept_services.click()

    def add_location(self):
        self.click_to_map_btn.click()
        self.click_to_map.click(position={"x": 410, "y": 272})

    def fill_description(self):
        self.description_button.click()
        self.description_area.fill("description")
        self.description_accept.click()

# class Create_order:
#     def __init__(self, page: Page):
#         self.page = page
#         self.create_order = page.get_by_role('button', name='Создать заказ')
#         self.data_from = page.locator('div.dp__input_wrap').nth(0)
#         self.data_to = page.locator('div.dp__input_wrap').nth(1)
#         self.full_work = page.locator('div.flex.gap-2 div.cursor-pointer svg').nth(0)
#         self.pay_with_document = page.locator('div.flex.gap-2 div.cursor-pointer svg').nth(0)
#         self.without_ = page.locator('div.flex.gap-2 div.cursor-pointer svg').nth(0)
