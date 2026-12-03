from pages.login_page import LoginPage

VALID_EMAIL = "test222@gmail.com"
VALID_PASSWORD = "Test12345!"

def test_login_success(driver):
    login_page = LoginPage(driver)

    login_page.open_login_page()
    login_page.fill_in_email_field(VALID_EMAIL)
    login_page.fill_in_password_field(VALID_PASSWORD)
    login_page.click_login_button()
    login_page.click_ok_button()

    assert login_page.is_logged_in() is True



