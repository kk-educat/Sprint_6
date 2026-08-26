from selenium.webdriver.common.by import By


# ФОРМА "ДЛЯ КОГО САМОКАТ"

# локаторы полей ввода
INPUT_NAME = (By.XPATH, "//input[@placeholder='* Имя']")
INPUT_SURNAME = (By.XPATH, "//input[@placeholder='* Фамилия']")
INPUT_ADDRESS = (By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']")
INPUT_STATION = (By.XPATH, "//input[@placeholder = '* Станция метро']")
INPUT_PHONE = (By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']")
# локаторы конкретных станций из выпадающего списка при нажатии на поле Станция метро
STATION_1 = (By.XPATH, "//div[text()='Сокольники']")
STATION_2 = (By.XPATH, "//div[text()='Лубянка']")
# локатор кнопки Далее
BUTTON_NEXT = (By.XPATH, "//button[text()='Далее']")

# ФОРМА "ПРО АРЕНДУ"

# локатор поля ввода даты
INPUT_DATE = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']")
# локаторы выпадающего списка "Срок аренды" и его опций
LIST_RENT_PERIOD = (By.CLASS_NAME, "Dropdown-arrow")
LIST_OPTION_2 = (By.XPATH, "//div[text()='двое суток']")
LIST_OPTION_3 = (By.XPATH, "//div[text()='трое суток']")
# локатор кнопки Заказать в середине страницы
BUTTON_ORDER = (By.XPATH, "//button[text()='Заказать' and contains(@class,'Button_Middle')]")

# ОКНО ПОДТВЕРЖДЕНИЯ ЗАКАЗА

# локатор кнопки Да
BUTTON_YES_ORDER = (By.XPATH, "//button[text()='Да']")

# ОКНО ЗАКАЗ ОФОРМЛЕН (ОКНО СТАТУСА ЗАКАЗА)

# локатор раздела, содержащего текст Заказ оформлен
DIV_ORDER_STATUS = (By.XPATH, "//div[contains(@class, 'Order_ModalHeader')]")
