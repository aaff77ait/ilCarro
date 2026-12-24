import pytest
from selenium import webdriver

from pages.login_page import LoginPage
from tests.test_login import VALID_EMAIL, VALID_PASSWORD


# это фикстура для SET-UP
# открытия Хрома
# переход на сайт
@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    # driver.implicitly_wait(10)
    driver.maximize_window()
    driver.get("https://demowebshop.tricentis.com/")
    yield driver  # это встроенный механизм PyTest, который передает driver в тесты

    driver.quit()  # это tear-down


# PyTest может использовать другую фикстуру как аргумент
# создадим фикстуру для того, чтобы работать
# под ЗАЛОГИНЕНЫМ пользователем:
@pytest.fixture
def authenticated_driver(driver):
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.fill_in_email_field(VALID_EMAIL)
    login_page.fill_in_password_field(VALID_PASSWORD)
    login_page.click_login_button()

    return driver
