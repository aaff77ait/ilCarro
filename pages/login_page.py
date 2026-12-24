from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from pages.base_page import BasePage
import logging

logger = logging.getLogger(__name__)
# подключаем логирование для этой страницы
# "__name__" - эта переменная содержит имя текущего модуля


class LoginPage(BasePage):

    # *** Убираем этот конструктор, так как
    # *** все это есть теперь в BasePage
    # *** см видео (12 Dec 00:30:00)
    # def __init__(self, driver):
    #     self.driver = driver
    #     self.wait = WebDriverWait(driver, 10)

    def open_login_page(self):
        # *** Убираем эту строку
        # *** все это есть теперь в BasePage
        # self.wait.until(expected_conditions.element_to_be_clickable(self.LINK_LOGIN)).click()
        logger.info("LOGGING-IN: Opening Login Page")
        self.click(BasePage.LINK_LOGIN)

    def fill_in_email_field(self, email):
        logger.info("LOGGING-IN: Filling In-Email Field")
        self.fill(BasePage.LOGIN_INPUT_BOX_EMAIL, email)

    def fill_in_password_field(self, password):
        logger.info("LOGGING-IN: Filling Password Field")
        self.fill(BasePage.LOGIN_INPUT_BOX_PASSWORD, password)

    def click_login_button(self):
        logger.info("LOGGING-IN: BTN - Clicking Login Button")
        self.click(BasePage.BTN_LOG_IN)

    def is_logged_in(self):
        try:
            WebDriverWait(self.driver, 5).until(
                expected_conditions.visibility_of_element_located(BasePage.BTN_LOGOUT)
            )
            return True
        except TimeoutException:
            return False

    def is_not_logged_in(self):
        try:
            WebDriverWait(self.driver, 10).until(
                expected_conditions.visibility_of_element_located(BasePage.ERROR_TEXT_LOGIN_FAILED)
            )
            return True
        except TimeoutException:
            return False
