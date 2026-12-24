from pages.login_page import LoginPage

VALID_EMAIL = "alexander.fokin+100@gmail.com"
VALID_PASSWORD = "Password123!"
INVALID_EMAIL = "wrong222111@gmail.com"


def test_login_success(driver):
    login_page = LoginPage(driver)

    login_page.open_login_page()
    login_page.fill_in_email_field(VALID_EMAIL)
    login_page.fill_in_password_field(VALID_PASSWORD)
    login_page.click_login_button()
    # login_page.click_ok_button()

    assert login_page.is_logged_in() is True


def test_login_failure_with_wrong_email(driver):
    login_page = LoginPage(driver)

    login_page.open_login_page()
    login_page.fill_in_email_field(INVALID_EMAIL) # Ошибка в емейле
    login_page.fill_in_password_field(VALID_PASSWORD)
    login_page.click_login_button()

    assert login_page.is_not_logged_in() is True

    # login_page.close_dialog_login_failed()
