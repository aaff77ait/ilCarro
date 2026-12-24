import uuid

from faker import Faker

from models.user import UserRegistration
from pages.registration_page import RegistrationPage


def test_registration_success_with_model(driver):
    registration_page = RegistrationPage(driver)
    random_suffix = uuid.uuid4().hex[:8]

    fake = Faker()

    # Здесь используем объект из "\models\user.py"
    # Добавляем фейкер
    user = UserRegistration(
        # f"Alexander{random_suffix}",
        first_name=fake.first_name(),
        last_name=fake.last_name(),
        email=f"alexander.fokin+{random_suffix}@gmail.com",
        password="Password123!",
        confirm_password="Password123!",
    )

    registration_page.open_registration_page()
    registration_page.fill_in_first_name_field(user.first_name)
    registration_page.fill_in_last_name_field(user.last_name)
    registration_page.fill_in_email_field(user.email)
    registration_page.fill_in_password_field(user.password)
    registration_page.fill_in_confirm_password_field(user.confirm_password)
    registration_page.click_register_button()
    registration_page.click_continue_after_register_button()

    assert registration_page.is_registered() is True
