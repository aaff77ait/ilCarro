from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from pages.base_page import BasePage


class RegistrationPage(BasePage):
    # *** Убираем этот конструктор, так как
    # *** все это есть теперь в BasePage
    # *** см видео (12 Dec 00:30:00)
    # def __init__(self, driver):
    #     self.driver = driver
    #     self.wait = WebDriverWait(driver, 10)

    def open_registration_page(self):
        # self.wait.until(expected_conditions.element_to_be_clickable(self.LINK_REGISTER)).click()
        self.click(BasePage.LINK_REGISTER)

    def fill_in_first_name_field(self, name):
        # field = self.wait.until(expected_conditions.visibility_of_element_located(self.INPUT_BOX_FIRST_NAME))
        # field.clear()
        # field.send_keys(name)
        self.fill(BasePage.INPUT_BOX_FIRST_NAME, name)

    def fill_in_last_name_field(self, last_name):
        # field = self.wait.until(expected_conditions.visibility_of_element_located(self.INPUT_BOX_LAST_NAME))
        # field.clear()
        # field.send_keys(last_name)
        self.fill(BasePage.INPUT_BOX_LAST_NAME, last_name)


    def fill_in_email_field(self, email):
        # field = self.wait.until(expected_conditions.visibility_of_element_located(self.INPUT_BOX_EMAIL))
        # field.clear()
        # field.send_keys(email)
        self.fill(BasePage.INPUT_BOX_EMAIL, email)

    def fill_in_password_field(self, password):
        # field = self.wait.until(expected_conditions.visibility_of_element_located(self.INPUT_BOX_PASSWORD))
        # field.clear()
        # field.send_keys(password)
        self.fill(BasePage.INPUT_BOX_PASSWORD, password)

    def fill_in_confirm_password_field(self, password):
        # field = self.wait.until(expected_conditions.visibility_of_element_located(self.INPUT_BOX_CONFIRM_PASSWORD))
        # field.clear()
        # field.send_keys(password)
        self.fill(BasePage.INPUT_BOX_CONFIRM_PASSWORD, password)

    def click_register_button(self):
        # self.wait.until(expected_conditions.element_to_be_clickable(self.BTN_REGISTER)).click()
        self.click(BasePage.BTN_REGISTER)

    def click_continue_after_register_button(self):
        # self.wait.until(expected_conditions.element_to_be_clickable(self.BTN_CONTINUE_AFTER_REGISTRATION)).click()
        self.click(BasePage.BTN_CONTINUE_AFTER_REGISTRATION)

    def is_registered(self):
        try:
            WebDriverWait(self.driver, 10).until(
                expected_conditions.visibility_of_element_located(BasePage.BTN_LOGOUT)
            )
            return True
        except TimeoutException:
            return False
