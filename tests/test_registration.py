from pages.base_page import BasePage
from pages.registration_page import RegistrationPage


def test_registration_success(driver):
    registration_page = RegistrationPage(driver)

    registration_page.open_registration_page()
    registration_page.fill_in_first_name_field(BasePage.VALID_FIRST_NAME)
    registration_page.fill_in_last_name_field(BasePage.VALID_LAST_NAME)
    registration_page.fill_in_email_field(BasePage.VALID_NEW_EMAIL)
    registration_page.fill_in_password_field(BasePage.VALID_PASSWORD)
    registration_page.fill_in_confirm_password_field(BasePage.VALID_PASSWORD)
    registration_page.click_register_button()
    registration_page.click_continue_after_register_button()

    assert registration_page.is_registered() is True
