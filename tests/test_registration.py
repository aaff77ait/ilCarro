import uuid

from pages.registration_page import RegistrationPage

random_suffix = uuid.uuid4().hex[:8]

VALID_FIRST_NAME = "Alex"
VALID_LAST_NAME = "Fokus"
VALID_EMAIL = f"alexander.fokin+{random_suffix}@gmail.com"
VALID_PASSWORD = "Password123!"



def test_registration_success(driver):
    registration_page = RegistrationPage(driver)

    registration_page.open_registration_page()
    registration_page.fill_in_first_name_field(VALID_FIRST_NAME)
    registration_page.fill_in_last_name_field(VALID_LAST_NAME)
    registration_page.fill_in_email_field(VALID_EMAIL)
    registration_page.fill_in_password_field(VALID_PASSWORD)
    registration_page.fill_in_confirm_password_field(VALID_PASSWORD)
    registration_page.click_register_button()
    registration_page.click_continue_after_register_button()

    assert registration_page.is_registered() is True

    # registration_page.click_ok_button_after_registration()
