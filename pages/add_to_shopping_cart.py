import logging

from selenium.common import TimeoutException
from selenium.webdriver.support import expected_conditions

from pages.base_page import BasePage

logger = logging.getLogger(__name__)

class AddToShoppingCart(BasePage):

    # *** Убираем этот конструктор, так как
    # *** все это есть теперь в BasePage
    # *** см видео (12 Dec 00:30:00)
    # def __init__(self, driver):
    #     self.driver = driver
    #     self.wait = WebDriverWait(driver, 10)

    def click_add_to_cart_button(self):
        logger.info("PURCHASE: Clicking BTN - Add To Shopping Cart")
        self.click(BasePage.BTN_ADD_TO_CART_ONE)

    def fill_in_recipient_name_field(self, recipient_name):
        logger.info("PURCHASE: Filling In Recipient Name Field")
        self.fill(BasePage.INPUT_BOX_RECIPIENT_NAME, recipient_name)

    def fill_in_recipient_email_field(self, recipient_email):
        logger.info("PURCHASE: Filling In Recipient Email Field")
        self.fill(BasePage.INPUT_BOX_RECIPIENT_EMAIL, recipient_email)

    def click_add_to_cart_button_two(self):
        logger.info("PURCHASE: Clicking BTN - Add To Shopping Cart")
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