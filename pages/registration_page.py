from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


class RegistrationPage:
    LINK_LOGIN = (By.XPATH, "/html/body/div[4]/div[1]/div[1]/div[2]/div[1]/ul/li[2]/a")
    LINK_REGISTER = (By.XPATH, "/html/body/div[4]/div[1]/div[1]/div[2]/div[1]/ul/li[1]/a")
    INPUT_BOX_FIRST_NAME = (By.XPATH, "/html/body/div[4]/div[1]/div[4]/div[2]/form/div/div[2]/div[2]/div[2]/div[2]/input")
    INPUT_BOX_LAST_NAME = (By.XPATH, "/html/body/div[4]/div[1]/div[4]/div[2]/form/div/div[2]/div[2]/div[2]/div[3]/input")
    INPUT_BOX_EMAIL = (By.XPATH, "/html/body/div[4]/div[1]/div[4]/div[2]/form/div/div[2]/div[2]/div[2]/div[4]/input")
    INPUT_BOX_PASSWORD = (By.XPATH, "/html/body/div[4]/div[1]/div[4]/div[2]/form/div/div[2]/div[3]/div[2]/div[1]/input")
    INPUT_BOX_CONFIRM_PASSWORD = (By.XPATH, "/html/body/div[4]/div[1]/div[4]/div[2]/form/div/div[2]/div[3]/div[2]/div[2]/input")
    # CHECK_BOX_AGREE = (By.XPATH, "/html/body/div/div/main/div/div/div/form/div[5]/input")
    BTN_REGISTER = (By.XPATH, "/html/body/div[4]/div[1]/div[4]/div[2]/form/div/div[2]/div[4]/input")
    BTN_CONTINUE_AFTER_REGISTRATION = (By.XPATH, "/html/body/div[4]/div[1]/div[4]/div[2]/div/div[2]/div[2]/input")
    BTN_LOGOUT = (By.XPATH, "/html/body/div[4]/div[1]/div[1]/div[2]/div[1]/ul/li[2]/a")

    # BTN_LOGOUT = (By.CSS_SELECTOR, "//button[text()='Log out']")
    # DIALOG_TEXT = (By.XPATH, "/html/body/div/div/main/div/div/div/form/div[1]/div/p")
    # BTN_OK_ON_SUCCESS_DIALOG = (By.XPATH, "/html/body/div/div/main/div/div/div/form/div[1]/div/div/button")
    # DIALOG_BTN_CLOSE = (By.XPATH, "/html/body/div/div/main/div/div/div/form/div[1]/div/div[2]/button")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # def open_login_page(self):
    #     self.wait.until(expected_conditions.element_to_be_clickable(self.LINK_LOGIN)).click()

    def open_registration_page(self):
        self.wait.until(expected_conditions.element_to_be_clickable(self.LINK_REGISTER)).click()

    def fill_in_first_name_field(self, name):
        field = self.wait.until(expected_conditions.visibility_of_element_located(self.INPUT_BOX_FIRST_NAME))
        field.clear()
        field.send_keys(name)

    def fill_in_last_name_field(self, last_name):
        field = self.wait.until(expected_conditions.visibility_of_element_located(self.INPUT_BOX_LAST_NAME))
        field.clear()
        field.send_keys(last_name)

    def fill_in_email_field(self, email):
        field = self.wait.until(expected_conditions.visibility_of_element_located(self.INPUT_BOX_EMAIL))
        field.clear()
        field.send_keys(email)

    def fill_in_password_field(self, password):
        field = self.wait.until(expected_conditions.visibility_of_element_located(self.INPUT_BOX_PASSWORD))
        field.clear()
        field.send_keys(password)

    def fill_in_confirm_password_field(self, password):
        field = self.wait.until(expected_conditions.visibility_of_element_located(self.INPUT_BOX_CONFIRM_PASSWORD))
        field.clear()
        field.send_keys(password)

    # def click_check_box_agree(self):
    #     self.wait.until(expected_conditions.element_to_be_clickable(self.CHECK_BOX_AGREE)).click()

    def click_register_button(self):
        self.wait.until(expected_conditions.element_to_be_clickable(self.BTN_REGISTER)).click()

    def click_continue_after_register_button(self):
        self.wait.until(expected_conditions.element_to_be_clickable(self.BTN_CONTINUE_AFTER_REGISTRATION)).click()

    def is_registered(self):
        try:
            WebDriverWait(self.driver, 10).until(
                expected_conditions.visibility_of_element_located(self.BTN_LOGOUT)
            )
            return True
        except TimeoutException:
            return False

    # def click_ok_button_after_registration(self):
    #     self.wait.until(expected_conditions.element_to_be_clickable(self.BTN_OK_ON_SUCCESS_DIALOG)).click()
