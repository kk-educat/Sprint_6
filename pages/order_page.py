from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.wait import WebDriverWait
import allure

import locators.order_page_locators as op_locators


class OrderPage:

    def __init__(self, driver):
        self.driver = driver

    @allure.step('Заполняем поле Имя')
    def input_name(self, name):
        self.driver.find_element(*op_locators.INPUT_NAME).send_keys(name)

    @allure.step('Заполняем поле Фамилия')
    def input_surname(self, surname):
        self.driver.find_element(*op_locators.INPUT_SURNAME).send_keys(surname)

    @allure.step('Заполняем поле Адрес')
    def input_address(self, address):
        self.driver.find_element(*op_locators.INPUT_ADDRESS).send_keys(address)

    # допустимыми значениями входного параметра station являются константы STATION_1 и STATION_2
    @allure.step('Выбираем станцию метро из выпадающего списка')
    def select_station(self, station):
        self.driver.find_element(*op_locators.INPUT_STATION).click()
        selected_station = WebDriverWait(self.driver, 3).until(ec.element_to_be_clickable(station))
        selected_station.click()

    @allure.step('Заполняем поле Телефон')
    def input_phone(self, phone):
        self.driver.find_element(*op_locators.INPUT_PHONE).send_keys(phone)

    @allure.step('Нажимаем кнопку Далее')
    def click_button_next(self):
        self.driver.find_element(*op_locators.BUTTON_NEXT).click()

    # допустимым форматом входного параметра date является строка вида "DD.MM.YYYY"
    @allure.step('Заполняем поле Когда привезти самокат')
    def input_date(self, date):
        self.driver.find_element(*op_locators.INPUT_DATE).send_keys(date)

    # допустимыми значениями входного параметра station являются константы LIST_OPTION_2 и LIST_OPTION_3
    @allure.step('Выбираем срок аренды из выпадающего списка')
    def select_rent_period(self, period):
        self.driver.find_element(*op_locators.LIST_RENT_PERIOD).click()
        selected_period = WebDriverWait(self.driver, 3).until(ec.element_to_be_clickable(period))
        selected_period.click()

    @allure.step('Нажимаем кнопку Заказать в форме "Про аренду"')
    def click_order_button(self):
        self.driver.find_element(*op_locators.BUTTON_ORDER).click()

    @allure.step('Нажимаем кнопку Да в окне подтверждения заказа')
    def click_button_yes_order(self):
        button = WebDriverWait(self.driver, 3).until(ec.element_to_be_clickable(op_locators.BUTTON_YES_ORDER))
        button.click()

    def do_order(self, name, surname, address, station, phone, date, period):
        self.input_name(name)
        self.input_surname(surname)
        self.input_address(address)
        self.select_station(station)
        self.input_phone(phone)
        self.click_button_next()
        self.input_date(date)
        self.select_rent_period(period)
        self.click_order_button()
        self.click_button_yes_order()

    @allure.step('Получаем текст заголовка окна со статусом заказа')
    def get_status_window_header_text(self):
        return self.driver.find_element(*op_locators.DIV_ORDER_STATUS).text
