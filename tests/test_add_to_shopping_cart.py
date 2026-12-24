from pages.add_to_shopping_cart import AddToShoppingCart

RECIPIENT_NAME = "Booby"
RECIPIENT_EMAIL = "test@gmail.com"


def test_add_to_shopping_cart(authenticated_driver):

    # берет из "conftest.py" инфу о логине и входит перед тестом в аккаунт
    # поэтому не "driver", а "authenticated_driver"
    add_to_shopping_cart_page = AddToShoppingCart(authenticated_driver)

    add_to_shopping_cart_page.click_add_to_cart_button()
    add_to_shopping_cart_page.fill_in_recipient_name_field(RECIPIENT_NAME)
    add_to_shopping_cart_page.fill_in_recipient_email_field(RECIPIENT_EMAIL)
    add_to_shopping_cart_page.click_add_to_cart_button_two()

    assert add_to_shopping_cart_page.is_item_added() is True