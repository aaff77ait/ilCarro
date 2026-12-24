import logging

from pages.add_to_shopping_cart import AddToShoppingCart
from pages.base_page import BasePage

logger = logging.getLogger(__name__)

def test_add_to_shopping_cart(authenticated_driver):

    # берет из "conftest.py" инфу о логине и входит перед тестом в аккаунт
    # поэтому не "driver", а "authenticated_driver"
    add_to_shopping_cart_page = AddToShoppingCart(authenticated_driver)

    add_to_shopping_cart_page.click_add_to_cart_button()
    add_to_shopping_cart_page.fill_in_recipient_name_field(BasePage.RECIPIENT_NAME)
    add_to_shopping_cart_page.fill_in_recipient_email_field(BasePage.RECIPIENT_EMAIL)
    add_to_shopping_cart_page.click_add_to_cart_button_two()

    assert add_to_shopping_cart_page.is_item_added() is True

    # добавил вывод счетчика товаров в корзине в консоль
    element = add_to_shopping_cart_page.find(BasePage.LINK_SHOPPING_CART_COUNTER)
    logger.info(f"Number of items in the cart: {element.text.strip()}")