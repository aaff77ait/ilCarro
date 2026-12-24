from pages.base_page import BasePage
from pages.login_page import LoginPage



def test_login_success(driver):
    login_page = LoginPage(driver)

    login_page.open_login_page()
    login_page.fill_in_email_field(BasePage.VALID_EMAIL)
    login_page.fill_in_password_field(BasePage.VALID_PASSWORD)
    login_page.click_login_button()

    assert login_page.is_logged_in() is True


def test_login_failure_with_wrong_email(driver):
    login_page = LoginPage(driver)

    login_page.open_login_page()
    login_page.fill_in_email_field(BasePage.INVALID_EMAIL) # Ошибка в емейле
    login_page.fill_in_password_field(BasePage.VALID_PASSWORD)
    login_page.click_login_button()

    assert login_page.is_not_logged_in() is True
