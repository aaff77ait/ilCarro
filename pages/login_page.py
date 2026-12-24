from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


class LoginPage:
    LINK_LOGIN = (By.XPATH, "/html/body/div[4]/div[1]/div[1]/div[2]/div[1]/ul/li[2]/a")
    INPUT_BOX_EMAIL = (By.XPATH, "/html/body/div[4]/div[1]/div[4]/div[2]/div/div[2]/div[1]/div[2]/div[2]/form/div[2]/input")
    INPUT_BOX_PASSWORD = (By.XPATH, "/html/body/div[4]/div[1]/div[4]/div[2]/div/div[2]/div[1]/div[2]/div[2]/form/div[3]/input")
    BTN_LOG_IN = (By.XPATH, "/html/body/div[4]/div[1]/div[4]/div[2]/div/div[2]/div[1]/div[2]/div[2]/form/div[5]/input")
    # BTN_OK_ON_SUCCESS_DIALOG = (By.XPATH, "//a[text()='OK'] | //button[text()='OK']")
    BTN_LOGOUT = (By.XPATH, "/html/body/div[4]/div[1]/div[1]/div[2]/div[1]/ul/li[2]/a")
    ERROR_TEXT_LOGIN_FAILED = (By.XPATH, "/html/body/div[4]/div[1]/div[4]/div[2]/div/div[2]/div[1]/div[2]/div[2]/form/div[1]/div/span")
    # DIALOG_BTN_CLOSE = (By.XPATH, "/html/body/div/div/main/div/div/div/form/div[1]/div/div[2]/button")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open_login_page(self):
        self.wait.until(expected_conditions.element_to_be_clickable(self.LINK_LOGIN)).click()

    def fill_in_email_field(self, email):
        field = self.wait.until(expected_conditions.visibility_of_element_located(self.INPUT_BOX_EMAIL))
        field.clear()
        field.send_keys(email)

    def fill_in_password_field(self, password):
        field = self.wait.until(expected_conditions.visibility_of_element_located(self.INPUT_BOX_PASSWORD))
        field.clear()
        field.send_keys(password)

    def click_login_button(self):
        self.wait.until(expected_conditions.element_to_be_clickable(self.BTN_LOG_IN)).click()

    # def click_ok_button(self):
    #     self.wait.until(expected_conditions.element_to_be_clickable(self.BTN_OK_ON_SUCCESS_DIALOG)).click()

    def is_logged_in(self):
        try:
            WebDriverWait(self.driver, 5).until(
                expected_conditions.visibility_of_element_located(self.BTN_LOGOUT)
            )
            return True
        except TimeoutException:
            return False

    def is_not_logged_in(self):
        try:
            WebDriverWait(self.driver, 10).until(
                expected_conditions.visibility_of_element_located(self.ERROR_TEXT_LOGIN_FAILED)
            )
            return True
        except TimeoutException:
            return False

    # def close_dialog_login_failed(self):
    #     self.wait.until(expected_conditions.element_to_be_clickable(self.DIALOG_BTN_CLOSE)).click()
