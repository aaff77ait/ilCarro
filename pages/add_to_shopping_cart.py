from selenium.common import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions

from pages.base_page import BasePage


class AddToShoppingCart(BasePage):

    # *** Убираем этот конструктор, так как
    # *** все это есть теперь в BasePage
    # *** см видео (12 Dec 00:30:00)
    # def __init__(self, driver):
    #     self.driver = driver
    #     self.wait = WebDriverWait(driver, 10)

    def click_add_to_cart_button(self):
        # self.wait.until(expected_conditions.element_to_be_clickable(self.BTN_ADD_TO_CART_ONE)).click()
        self.click(BasePage.BTN_ADD_TO_CART_ONE)

    def fill_in_recipient_name_field(self, recipient_name):
        # field = self.wait.until(expected_conditions.visibility_of_element_located(self.INPUT_BOX_RECIPIENT_NAME))
        # field.clear()
        # field.send_keys(recipient_name)
        self.fill(BasePage.INPUT_BOX_RECIPIENT_NAME, recipient_name)

    def fill_in_recipient_email_field(self, recipient_email):
        # field = self.wait.until(expected_conditions.visibility_of_element_located(self.INPUT_BOX_RECIPIENT_EMAIL))
        # field.clear()
        # field.send_keys(recipient_email)
        self.fill(BasePage.INPUT_BOX_RECIPIENT_EMAIL, recipient_email)

    def click_add_to_cart_button_two(self):
        # self.wait.until(expected_conditions.element_to_be_clickable(self.BTN_ADD_TO_CART_TWO)).click()
        self.click(BasePage.BTN_ADD_TO_CART_TWO)

    def is_item_added(self):
        def counter_is_not_zero(driver):
            element = expected_conditions.visibility_of_element_located(BasePage.LINK_SHOPPING_CART_COUNTER)(driver)
            return bool(element) and element.text.strip() not in ("", "(0)")

        try:
            self.wait.until(counter_is_not_zero)
            return True
        except TimeoutException:
            return False