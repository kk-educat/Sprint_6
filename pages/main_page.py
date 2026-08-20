from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.wait import WebDriverWait
from selenium.common.exceptions import ElementClickInterceptedException
import allure

import locators.main_page_locators as mp_locators


class MainPage:

    # ссылка на главную страницу сервися Я.Самокат
    MAIN_PAGE_LINK = 'https://qa-scooter.praktikum-services.ru/'
    # ожидаемый текст ответов на каждый "вопрос о важном"
    A0_EXPECTED_VALUE = 'Сутки — 400 рублей. Оплата курьеру — наличными или картой.'
    A1_EXPECTED_VALUE = 'Пока что у нас так: один заказ — один самокат. Если хотите покататься с друзьями, можете просто сделать несколько заказов — один за другим.'
    A2_EXPECTED_VALUE = 'Допустим, вы оформляете заказ на 8 мая. Мы привозим самокат 8 мая в течение дня. Отсчёт времени аренды начинается с момента, когда вы оплатите заказ курьеру. Если мы привезли самокат 8 мая в 20:30, суточная аренда закончится 9 мая в 20:30.'
    A3_EXPECTED_VALUE = 'Только начиная с завтрашнего дня. Но скоро станем расторопнее.'
    A4_EXPECTED_VALUE = 'Пока что нет! Но если что-то срочное — всегда можно позвонить в поддержку по красивому номеру 1010.'
    A5_EXPECTED_VALUE = 'Самокат приезжает к вам с полной зарядкой. Этого хватает на восемь суток — даже если будете кататься без передышек и во сне. Зарядка не понадобится.'
    A6_EXPECTED_VALUE = 'Да, пока самокат не привезли. Штрафа не будет, объяснительной записки тоже не попросим. Все же свои.'
    A7_EXPECTED_VALUE = 'Да, обязательно. Всем самокатов! И Москве, и Московской области.'

    def __init__(self, driver):
        self.driver = driver

    @allure.step('Открываем главную страницу')
    def open(self):
        self.driver.get(self.MAIN_PAGE_LINK)

    @allure.step('Закрываем всплывающее окно-предупреждение о сборе cookies')
    def accept_cookies(self):
        # ожидаем появления предупреждения
        # (метод visibility_of_element_located принимает на вход кортеж, поэтому распаковка при помощи * не нужна)
        cookies_btn = WebDriverWait(self.driver, 5).until(ec.visibility_of_element_located(mp_locators.COOKIES_BUTTON))
        # кликаем по кнопке "Да все привыкли"
        cookies_btn.click()

    @allure.step('Ожидаем, когда страница загрузится и вопрос появится на странице')
    def wait_question(self, question_number):
        WebDriverWait(self.driver, 5).until(
            ec.visibility_of_element_located((mp_locators.QUESTION[0], mp_locators.QUESTION[1].format(question_number))))
    
    @allure.step('Скроллим к нужному вопросу')
    def scroll_to_question(self, question_number):
        question = self.driver.find_element(mp_locators.QUESTION[0], mp_locators.QUESTION[1].format(question_number))
        self.driver.execute_script("arguments[0].scrollIntoView();", question)

    @allure.step('Открываем ответ нажатием на вопрос')
    def click_question(self, question_number):
        question = self.driver.find_element(mp_locators.QUESTION[0], mp_locators.QUESTION[1].format(question_number))
        try:
            question.click() # пытаемся кликнуть по вопросу
        except ElementClickInterceptedException:
            self.driver.execute_script("arguments[0].click();", question) # если не получилось, кликаем через java script

    @allure.step('Ожидаем, когда текст ответа будет виден на странице')
    def wait_answer(self, answer_number):
        WebDriverWait(self.driver, 5).until(
            ec.visibility_of_element_located((mp_locators.ANSWER[0], mp_locators.ANSWER[1].format(answer_number))))

    @allure.step('Получаем текст ответа на вопрос')
    def get_answer(self, answer_number):
        return self.driver.find_element(mp_locators.ANSWER[0], mp_locators.ANSWER[1].format(answer_number)).text

    def open_question_and_get_answer(self, question_number):
        self.wait_question(question_number)
        self.scroll_to_question(question_number)
        self.click_question(question_number)
        self.wait_answer(question_number)
        return self.get_answer(question_number)

    # допустимыми значениями входного параметра station являются константы ORDER_BUTTON_1 и ORDER_BUTTON_2
    @allure.step('Нажимаем на кнопку Заказать на главной странице')
    def click_order_button(self, locator):
        # при вызове метода find_element производится распаковка локатора на отдельные элементы при помощи *
        self.driver.find_element(*locator).click()
