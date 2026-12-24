import uuid

from models.user import UserRegistration
from pages.registration_page import RegistrationPage


def test_registration_success_with_model(driver):
    registration_page = RegistrationPage(driver)
    random_suffix = uuid.uuid4().hex[:8]

    # Здесь используем объект из "\models\user.py"
    user = UserRegistration(
        f"Alexander{random_suffix}",
        f"Fokin{random_suffix}",
        f"alexander.fokin+{random_suffix}@gmail.com",
        "Password123!",
        "Password123!"

    )

    # registration_page.open_login_page()
    registration_page.open_registration_page()
    registration_page.fill_in_first_name_field(user.first_name)
    registration_page.fill_in_last_name_field(user.last_name)
    registration_page.fill_in_email_field(user.email)
    registration_page.fill_in_password_field(user.password)
    registration_page.fill_in_confirm_password_field(user.confirm_password)
    # registration_page.click_check_box_agree()
    registration_page.click_register_button()
    registration_page.click_continue_after_register_button()

    assert registration_page.is_registered() is True

    # registration_page.click_ok_button_after_registration()
