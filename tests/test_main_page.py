import pytest
import allure
from selenium import webdriver

from pages.main_page import MainPage
from pages.base_page import BasePage


# параметры, используемые для параметризации тест-кейса
QUESTION_TEST_DATA = [
    [0, MainPage.A0_EXPECTED_VALUE],
    [1, MainPage.A1_EXPECTED_VALUE],
    [2, MainPage.A2_EXPECTED_VALUE],
    [3, MainPage.A3_EXPECTED_VALUE],
    [4, MainPage.A4_EXPECTED_VALUE],
    [5, MainPage.A5_EXPECTED_VALUE],
    [6, MainPage.A6_EXPECTED_VALUE],
    [7, MainPage.A7_EXPECTED_VALUE]
]

class TestMainPage:

    driver = None

    # pytest автоматически выполняет данный метод единожды перед всеми тестами класса
    @classmethod
    def setup_class(cls):
        cls.driver = webdriver.Firefox()
        # закрываем окно-предупреждение о сборе cookies
        main_page = MainPage(cls.driver)
        main_page.open()
        main_page.accept_cookies()

    @allure.title('Проверка текста ответа при нажатии на вопрос №{question_number} в разделе Вопросы о важном')
    @pytest.mark.parametrize('question_number, expected_answer', QUESTION_TEST_DATA)
    def test_answer_for_question_is_correct(self, question_number, expected_answer):
        main_page = MainPage(self.driver)
        main_page.open()
        answer = main_page.open_question_and_get_answer(question_number)
        assert answer == expected_answer

    @allure.title('Проверка открытия страницы Дзена при нажатии на логотип Яндекса')
    @allure.description("Дополнительное условие: страница Дзена должна открыться в новой вкладке")
    def test_click_yandex_logo_correct_redirection(self):
        main_page = MainPage(self.driver)
        base_page = BasePage(self.driver)
        main_page.open()
        base_page.open_dzen_by_yandex_logo_clicking()
        assert base_page.DZEN_LINK in self.driver.current_url

    # pytest автоматически выполняет данный метод единожды после всех тестов класса
    @classmethod
    def teardown_class(cls):
        cls.driver.quit()
