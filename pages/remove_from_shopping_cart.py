from selenium.common import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from pages.base_page import BasePage


class RemoveFromShoppingCart(BasePage):

    def click_add_to_cart_button(self):
        self.click(BasePage.BTN_ADD_TO_CART_ONE)

    def fill_in_recipient_name_field(self, recipient_name):
        self.fill(BasePage.INPUT_BOX_RECIPIENT_NAME, recipient_name)

    def fill_in_recipient_email_field(self, recipient_email):
        self.fill(BasePage.INPUT_BOX_RECIPIENT_EMAIL, recipient_email)

    def click_add_to_cart_button_two(self):
        self.click(BasePage.BTN_ADD_TO_CART_TWO)

    def click_add_to_open_shopping_cart_button(self):
        # self.wait.until(expected_conditions.element_to_be_clickable(self.LINK_SHOPPING_CART)).click()
        self.click(BasePage.LINK_SHOPPING_CART)

    def click_to_select_checkbox(self):
        # self.wait.until(expected_conditions.element_to_be_clickable(self.IN_SHOPPING_CART_CHECK_BOX)).click()
        self.click(BasePage.IN_SHOPPING_CART_CHECK_BOX)


    def click_to_delete_selected_item(self):
        # self.wait.until(expected_conditions.element_to_be_clickable(self.IN_SHOPPING_CART_BTN_UPDATE)).click()
        self.click(BasePage.IN_SHOPPING_CART_BTN_UPDATE)


    def is_deleted(self):
        try:
            WebDriverWait(self.driver, 10).until(
                expected_conditions.text_to_be_present_in_element(BasePage.IN_SHOPPING_CART_EMPTY_TEXT, "Your Shopping Cart is empty!")
            )
            return True
        except TimeoutException:
            return False