from pages.add_to_shopping_cart import AddToShoppingCart
from pages.base_page import BasePage


def test_add_to_shopping_cart(authenticated_driver):

    # берет из "conftest.py" инфу о логине и входит перед тестом в аккаунт
    # поэтому не "driver", а "authenticated_driver"
    add_to_shopping_cart_page = AddToShoppingCart(authenticated_driver)

    add_to_shopping_cart_page.click_add_to_cart_button()
    add_to_shopping_cart_page.fill_in_recipient_name_field(BasePage.RECIPIENT_NAME)
    add_to_shopping_cart_page.fill_in_recipient_email_field(BasePage.RECIPIENT_EMAIL)
    add_to_shopping_cart_page.click_add_to_cart_button_two()

    assert add_to_shopping_cart_page.is_item_added() is True