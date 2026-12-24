from pages.remove_from_shopping_cart import RemoveFromShoppingCart

RECIPIENT_NAME = "Booby"
RECIPIENT_EMAIL = "test@gmail.com"


def test_delete_from_shopping_cart(authenticated_driver):

    # берет из "conftest.py" инфу о логине и входит перед тестом в аккаунт
    # поэтому не "driver", а "authenticated_driver"
    delete_from_shopping_cart_page = RemoveFromShoppingCart(authenticated_driver)

    delete_from_shopping_cart_page.click_add_to_cart_button()
    delete_from_shopping_cart_page.fill_in_recipient_name_field(RECIPIENT_NAME)
    delete_from_shopping_cart_page.fill_in_recipient_email_field(RECIPIENT_EMAIL)
    delete_from_shopping_cart_page.click_add_to_cart_button_two()
    delete_from_shopping_cart_page.click_add_to_open_shopping_cart_button()

    delete_from_shopping_cart_page.click_to_select_checkbox()
    delete_from_shopping_cart_page.click_to_delete_selected_item()

    assert delete_from_shopping_cart_page.is_deleted() is True