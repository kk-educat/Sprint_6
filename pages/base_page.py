from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.wait import WebDriverWait
import allure

import locators.base_page_locators as bp_locators


class BasePage:

    DZEN_LINK = 'https://dzen.ru'

    def __init__(self, driver):
        self.driver = driver

    # входной параметр locator должен быть кортежем из двух элементов
    def find_locator_and_wait_visibility(self, locator):
        return WebDriverWait(self.driver, 5).until(ec.visibility_of_element_located(locator))
    
    # входной параметр locator должен быть кортежем из двух элементов
    def find_locator_and_wait_clickability(self, locator):
        return WebDriverWait(self.driver, 5).until(ec.element_to_be_clickable(locator))

    def scroll_to_element(self, element):
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    def click_if_present(self, locator):
        # вместо find_element используем find_elements, который при отсутствии элемента
        # возвращает пустой список, а не исключение
        elements = self.driver.find_elements(*locator)
        # если список найденных элементов не пустой, кликаем по первому в списке
        # (сделано допущение, что на странице может быть только один элемент)
        if elements:
            elements[0].click()

    @allure.step('Кликаем по логотипу Яндекса в шапке страницы')
    def click_yandex_logo(self):
        # при вызове метода find_element производится распаковка локатора на отдельные элементы при помощи *
        self.driver.find_element(*bp_locators.YANDEX_LOGO).click()

    @allure.step('Ожидаем появления новой вкладки браузера')
    def wait_new_tab_appearence(self):
        WebDriverWait(self.driver, 10).until(ec.number_of_windows_to_be(2))

    @allure.step('Переходим на новую вкладку браузера')
    def go_to_new_tab(self):
        self.driver.switch_to.window(self.driver.window_handles[1])

    @allure.step("Ожидаем, когда url-адрес в новой вкладке будет указывать на Дзен")
    def wait_dzen_url(self):
        WebDriverWait(self.driver, 10).until(ec.url_contains(self.DZEN_LINK))

    def open_dzen_by_yandex_logo_clicking(self):
        self.click_yandex_logo()
        self.wait_new_tab_appearence()
        self.go_to_new_tab()
        self.wait_dzen_url()

    @allure.step('Кликаем по логотипу Самоката в шапке страницы')
    def click_scooter_logo(self):
        self.driver.find_element(*bp_locators.SCOOTER_LOGO).click()
    