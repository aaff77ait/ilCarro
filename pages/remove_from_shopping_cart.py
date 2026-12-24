from selenium.common import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from pages.base_page import BasePage


class RemoveFromShoppingCart(BasePage):
    BTN_ADD_TO_CART_ONE = (By.XPATH, "/html/body/div[4]/div[1]/div[4]/div[3]/div/div/div[3]/div[2]/div/div[2]/div[3]/div[2]/input")
    INPUT_BOX_RECIPIENT_NAME = (By.XPATH, "/html/body/div[4]/div[1]/div[4]/div[2]/div[2]/div/form/div/div[1]/div[2]/div[4]/div[1]/input")
    INPUT_BOX_RECIPIENT_EMAIL = (By.XPATH, "/html/body/div[4]/div[1]/div[4]/div[2]/div[2]/div/form/div/div[1]/div[2]/div[4]/div[2]/input")
    BTN_ADD_TO_CART_TWO = (By.XPATH, "/html/body/div[4]/div[1]/div[4]/div[2]/div[2]/div/form/div/div[1]/div[2]/div[6]/div/input[2]")
    LINK_SHOPPING_CART = (By.XPATH, "/html/body/div[4]/div[1]/div[1]/div[2]/div[1]/ul/li[3]/a/span[1]")
    LINK_SHOPPING_CART_COUNTER = (By.XPATH, "/html/body/div[4]/div[1]/div[1]/div[2]/div[1]/ul/li[3]/a/span[2]")
    IN_SHOPPING_CART_CHECK_BOX = (By.XPATH, "/html/body/div[4]/div[1]/div[4]/div/div/div[2]/div/form/table/tbody/tr/td[1]/input")
    IN_SHOPPING_CART_BTN_UPDATE = (By.XPATH, "/html/body/div[4]/div[1]/div[4]/div/div/div[2]/div/form/div[1]/div/input[1]")
    IN_SHOPPING_CART_EMPTY_TEXT = (By.XPATH, "/html/body/div[4]/div[1]/div[4]/div/div[2]/div[2]/div")


    def click_add_to_cart_button(self):
        self.click(self.BTN_ADD_TO_CART_ONE)

    def fill_in_recipient_name_field(self, recipient_name):
        self.fill(self.INPUT_BOX_RECIPIENT_NAME, recipient_name)

    def fill_in_recipient_email_field(self, recipient_email):
        self.fill(self.INPUT_BOX_RECIPIENT_EMAIL, recipient_email)

    def click_add_to_cart_button_two(self):
        self.click(self.BTN_ADD_TO_CART_TWO)

    def click_add_to_open_shopping_cart_button(self):
        # self.wait.until(expected_conditions.element_to_be_clickable(self.LINK_SHOPPING_CART)).click()
        self.click(self.LINK_SHOPPING_CART)

    def click_to_select_checkbox(self):
        # self.wait.until(expected_conditions.element_to_be_clickable(self.IN_SHOPPING_CART_CHECK_BOX)).click()
        self.click(self.IN_SHOPPING_CART_CHECK_BOX)


    def click_to_delete_selected_item(self):
        # self.wait.until(expected_conditions.element_to_be_clickable(self.IN_SHOPPING_CART_BTN_UPDATE)).click()
        self.click(self.IN_SHOPPING_CART_BTN_UPDATE)


    def is_deleted(self):
        try:
            WebDriverWait(self.driver, 10).until(
                expected_conditions.text_to_be_present_in_element(self.IN_SHOPPING_CART_EMPTY_TEXT, "Your Shopping Cart is empty!")
            )
            return True
        except TimeoutException:
            return False