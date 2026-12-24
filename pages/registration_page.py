import logging

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from pages.base_page import BasePage

logger = logging.getLogger(__name__)

class RegistrationPage(BasePage):
    # *** Убираем этот конструктор, так как
    # *** все это есть теперь в BasePage
    # *** см видео (12 Dec 00:30:00)
    # def __init__(self, driver):
    #     self.driver = driver
    #     self.wait = WebDriverWait(driver, 10)

    def open_registration_page(self):
        logger.info("REG: Opening Registration Page")
        self.click(BasePage.LINK_REGISTER)

    def fill_in_first_name_field(self, name):
        logger.info("REG: Filling In First Name Field")
        self.fill(BasePage.INPUT_BOX_FIRST_NAME, name)

    def fill_in_last_name_field(self, last_name):
        logger.info("REG: Filling In Last Name Field")
        self.fill(BasePage.INPUT_BOX_LAST_NAME, last_name)


    def fill_in_email_field(self, email):
        logger.info("REG: Filling In Email Field")
        self.fill(BasePage.INPUT_BOX_EMAIL, email)

    def fill_in_password_field(self, password):
        logger.info("REG: Filling In Password Field")
        self.fill(BasePage.INPUT_BOX_PASSWORD, password)

    def fill_in_confirm_password_field(self, password):
        logger.info("REG: Filling In Confirm Password Field")
        self.fill(BasePage.INPUT_BOX_CONFIRM_PASSWORD, password)

    def click_register_button(self):
        logger.info("REG: BTN - Clicking Register Button")
        self.click(BasePage.BTN_REGISTER)

    def click_continue_after_register_button(self):
        logger.info("REG: BTN - Clicking Continue After Register Button")
        self.click(BasePage.BTN_CONTINUE_AFTER_REGISTRATION)

    def is_registered(self):
        try:
            WebDriverWait(self.driver, 10).until(
                expected_conditions.visibility_of_element_located(BasePage.BTN_LOGOUT)
            )
            return True
        except TimeoutException:
            return False
