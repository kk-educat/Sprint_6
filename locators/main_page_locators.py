from selenium.webdriver.common.by import By


# кнопка "Да все привыкли" во всплывающем окне-предупреждении о сборе cookies
COOKIES_BUTTON = (By.ID, "rcc-confirm-button")

# локатор вопросов о важном (второй элемент локатора - f-строка, параметризируемая числом от 0 до 7)
QUESTION = (By.ID, "accordion__heading-{}")
# локатор ответов на вопросы о важном (второй элемент локатора - f-строка, параметризируемая числом от 0 до 7)
ANSWER = (By.XPATH, "//div[@id='accordion__panel-{}']//p")

# локатор кнопки Заказать в шапке страницы
ORDER_BUTTON_1 = (By.XPATH, "//div[contains(@class, 'Header_Nav')]//button[text()='Заказать']")
# локатор кнопки Заказать в середине страницы
ORDER_BUTTON_2 = (By.XPATH, "//button[contains(@class, 'Button_Middle')]")
