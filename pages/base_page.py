import uuid

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


class BasePage:

    random_suffix = uuid.uuid4().hex[:8]

    VALID_FIRST_NAME = "Alex"
    VALID_LAST_NAME = "Fokus"
    VALID_EMAIL = f"alexander.fokin+100@gmail.com"
    VALID_NEW_EMAIL = f"alexander.fokin+{random_suffix}@gmail.com"
    INVALID_EMAIL = "wrong222111@gmail.com"
    VALID_PASSWORD = "Password123!"
    RECIPIENT_NAME = "Booby"
    RECIPIENT_EMAIL = "test@gmail.com"

    LINK_LOGIN = (By.XPATH, "/html/body/div[4]/div[1]/div[1]/div[2]/div[1]/ul/li[2]/a")
    LINK_REGISTER = (By.XPATH, "/html/body/div[4]/div[1]/div[1]/div[2]/div[1]/ul/li[1]/a")
    INPUT_BOX_FIRST_NAME = (By.XPATH, "/html/body/div[4]/div[1]/div[4]/div[2]/form/div/div[2]/div[2]/div[2]/div[2]/input")
    INPUT_BOX_LAST_NAME = (By.XPATH, "/html/body/div[4]/div[1]/div[4]/div[2]/form/div/div[2]/div[2]/div[2]/div[3]/input")
    INPUT_BOX_EMAIL = (By.XPATH, "/html/body/div[4]/div[1]/div[4]/div[2]/form/div/div[2]/div[2]/div[2]/div[4]/input")
    INPUT_BOX_PASSWORD = (By.XPATH, "/html/body/div[4]/div[1]/div[4]/div[2]/form/div/div[2]/div[3]/div[2]/div[1]/input")
    LOGIN_INPUT_BOX_EMAIL = (By.XPATH, "/html/body/div[4]/div[1]/div[4]/div[2]/div/div[2]/div[1]/div[2]/div[2]/form/div[2]/input")
    LOGIN_INPUT_BOX_PASSWORD = (By.XPATH, "/html/body/div[4]/div[1]/div[4]/div[2]/div/div[2]/div[1]/div[2]/div[2]/form/div[3]/input")
    INPUT_BOX_CONFIRM_PASSWORD = (By.XPATH, "/html/body/div[4]/div[1]/div[4]/div[2]/form/div/div[2]/div[3]/div[2]/div[2]/input")
    BTN_REGISTER = (By.XPATH, "/html/body/div[4]/div[1]/div[4]/div[2]/form/div/div[2]/div[4]/input")
    BTN_CONTINUE_AFTER_REGISTRATION = (By.XPATH, "/html/body/div[4]/div[1]/div[4]/div[2]/div/div[2]/div[2]/input")
    BTN_LOGOUT = (By.XPATH, "/html/body/div[4]/div[1]/div[1]/div[2]/div[1]/ul/li[2]/a")
    BTN_LOG_IN = (By.XPATH, "/html/body/div[4]/div[1]/div[4]/div[2]/div/div[2]/div[1]/div[2]/div[2]/form/div[5]/input")
    ERROR_TEXT_LOGIN_FAILED = (By.XPATH, "/html/body/div[4]/div[1]/div[4]/div[2]/div/div[2]/div[1]/div[2]/div[2]/form/div[1]/div/span")
    BTN_ADD_TO_CART_ONE = (By.XPATH, "/html/body/div[4]/div[1]/div[4]/div[3]/div/div/div[3]/div[2]/div/div[2]/div[3]/div[2]/input")
    INPUT_BOX_RECIPIENT_NAME = (By.XPATH, "/html/body/div[4]/div[1]/div[4]/div[2]/div[2]/div/form/div/div[1]/div[2]/div[4]/div[1]/input")
    INPUT_BOX_RECIPIENT_EMAIL = (By.XPATH, "/html/body/div[4]/div[1]/div[4]/div[2]/div[2]/div/form/div/div[1]/div[2]/div[4]/div[2]/input")
    BTN_ADD_TO_CART_TWO = (By.XPATH, "/html/body/div[4]/div[1]/div[4]/div[2]/div[2]/div/form/div/div[1]/div[2]/div[6]/div/input[2]")
    LINK_SHOPPING_CART = (By.XPATH, "/html/body/div[4]/div[1]/div[1]/div[2]/div[1]/ul/li[3]/a/span[1]")
    LINK_SHOPPING_CART_COUNTER = (By.XPATH, "/html/body/div[4]/div[1]/div[1]/div[2]/div[1]/ul/li[3]/a/span[2]")
    IN_SHOPPING_CART_CHECK_BOX = (By.XPATH, "/html/body/div[4]/div[1]/div[4]/div/div/div[2]/div/form/table/tbody/tr/td[1]/input")
    IN_SHOPPING_CART_BTN_UPDATE = (By.XPATH, "/html/body/div[4]/div[1]/div[4]/div/div/div[2]/div/form/div[1]/div/input[1]")
    IN_SHOPPING_CART_EMPTY_TEXT = (By.XPATH, "/html/body/div[4]/div[1]/div[4]/div/div[2]/div[2]/div")



    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # здесь создаем УНИВЕРСАЛЬНЫЕ методы для
    # find / fill / click
    # чтобы переиспользовать эти методы на остальных страницах

    def find(self, locator):
        return self.wait.until(expected_conditions.visibility_of_element_located(locator))
        # * -- распаковка кортежа (все элементы передвигаются исключительно по имени)

    def click(self, locator):
        self.wait.until(expected_conditions.element_to_be_clickable(locator)).click()

    def fill(self, locator, text):
        field = self.find(locator)
        field.clear()
        field.send_keys(text)



