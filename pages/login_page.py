from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class LoginPage:
    LINK_LOGIN = (By.XPATH, "//a[@href='/login' and normalize-space()='Log in']")
    INPUT_BOX_EMAIL = (By.CSS_SELECTOR, "input[name='username'][type='email']")
    INPUT_BOX_PASSWORD = (By.CSS_SELECTOR, "input[name='password'][type='password']")
    BTN_YALLA = (By.CSS_SELECTOR, "button[type='submit']")
    BTN_OK_ON_SUCCESS_DIALOG = (By.XPATH, "//a[text()='OK'] | //button[text()='OK']")
    BTN_LOGOUT = (By.XPATH, "//button[text()='Log out']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open_login_page(self):
        self.wait.until(EC.element_to_be_clickable(self.LINK_LOGIN)).click()

    def fill_in_email_field(self, email):
        field = self.wait.until(EC.visibility_of_element_located(self.INPUT_BOX_EMAIL))
        field.clear()
        field.send_keys(email)

    def fill_in_password_field(self, password):
        field = self.wait.until(EC.visibility_of_element_located(self.INPUT_BOX_PASSWORD))
        field.clear()
        field.send_keys(password)

    def click_login_button(self):
        self.wait.until(EC.element_to_be_clickable(self.BTN_YALLA)).click()

    def click_ok_button(self):
        self.wait.until(EC.element_to_be_clickable(self.BTN_OK_ON_SUCCESS_DIALOG)).click()

    def is_logged_in(self):
        try:
            WebDriverWait(self.driver, 5).until(
                EC.visibility_of_element_located(self.BTN_LOGOUT)
            )
            return True
        except TimeoutException:
            return False