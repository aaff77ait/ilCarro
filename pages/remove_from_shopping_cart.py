import logging

from selenium.common import TimeoutException
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from pages.base_page import BasePage

logger = logging.getLogger(__name__)

class RemoveFromShoppingCart(BasePage):

    def click_add_to_cart_button(self):
        logger.info("DELETE ITEM FROM CART: Clicking BTN - Add To Shopping Cart")
        self.click(BasePage.BTN_ADD_TO_CART_ONE)

    def fill_in_recipient_name_field(self, recipient_name):
        logger.info("DELETE ITEM FROM CART: Filling In Recipient Name Field")
        self.fill(BasePage.INPUT_BOX_RECIPIENT_NAME, recipient_name)

    def fill_in_recipient_email_field(self, recipient_email):
        logger.info("DELETE ITEM FROM CART: Filling In Recipient Email Field")
        self.fill(BasePage.INPUT_BOX_RECIPIENT_EMAIL, recipient_email)

    def click_add_to_cart_button_two(self):
        logger.info("DELETE ITEM FROM CART: Clicking BTN - Add To Shopping Cart TWO")
        self.click(BasePage.BTN_ADD_TO_CART_TWO)

    def click_open_shopping_cart_button(self):
        logger.info("DELETE ITEM FROM CART: Clicking BTN - Open Shopping Cart")
        self.click(BasePage.LINK_SHOPPING_CART)

    def click_to_select_checkbox(self):
        logger.info("DELETE ITEM FROM CART: Selecting Item's Check box")
        self.click(BasePage.IN_SHOPPING_CART_CHECK_BOX)


    def click_to_delete_selected_item(self):
        logger.info("DELETE ITEM FROM CART: Clicking BTN - Delete Selected Item")
        self.click(BasePage.IN_SHOPPING_CART_BTN_UPDATE)


    def is_deleted(self):
        try:
            WebDriverWait(self.driver, 10).until(
                expected_conditions.text_to_be_present_in_element(BasePage.IN_SHOPPING_CART_EMPTY_TEXT, "Your Shopping Cart is empty!")
            )
            return True
        except TimeoutException:
            return False