import pytest
import allure
from selenium import webdriver

from pages.order_page import OrderPage
from pages.main_page import MainPage
from pages.base_page import BasePage

import locators.order_page_locators as op_locators
import locators.main_page_locators as mp_locators


# наборы тестовых данных
ORDER_DATA_1 = ['Иван', 'Васильев', 'Москва, ул.Пролетарская, дом 1', op_locators.STATION_1, '+79123456789', '12.12.2026', op_locators.LIST_OPTION_2]
ORDER_DATA_2 = ['Василий', 'Иванов', 'Москва, ул.Буржуазная, дом 2', op_locators.STATION_2, '89987654321', '01.01.2027', op_locators.LIST_OPTION_3]
# параметры, используемые для параметризации тест-кейса
PARAM_DATA = [
    [mp_locators.ORDER_BUTTON_1, ORDER_DATA_1, 'в заголовке'],
    [mp_locators.ORDER_BUTTON_2, ORDER_DATA_2, 'в середине']
]

class TestOrderPage:

    driver = None

    @classmethod
    def setup_class(cls):
        cls.driver = webdriver.Firefox()
        # закрываем окне-предупреждение о сборе cookies
        try:
            main_page = MainPage(cls.driver)
            main_page.open()
            main_page.accept_cookies()
        except Exception:
            cls.driver.quit()
            # пробрасываем исключение дальше, чтобы тесты не запустились на сломанном окружении
            raise

    @pytest.mark.parametrize('locator, test_data, where', PARAM_DATA)
    def test_making_order_success(self, locator, test_data, where):
        allure.dynamic.title(f'Проверка возможности совершения заказа через кнопку {where} главной страницы')
        order_page = OrderPage(self.driver)
        main_page = MainPage(self.driver)
        main_page.open()
        main_page.click_order_button(locator)
        order_page.do_order(*test_data)
        status = order_page.get_status_window_header_text()
        assert 'Заказ оформлен' in status

    @allure.title('Проверка открытия страницы Дзена при нажатии на логотип Яндекса')
    @allure.description("Дополнительное условие: страница Дзена должна открыться в новой вкладке")
    def test_click_scooter_logo_open_main_page(self):
        base_page = BasePage(self.driver)
        main_page = MainPage(self.driver)
        main_page.open()
        main_page.click_order_button(mp_locators.ORDER_BUTTON_1)
        base_page.click_scooter_logo()
        assert self.driver.current_url == main_page.MAIN_PAGE_LINK

    @classmethod
    def teardown_class(cls):
        cls.driver.quit()
