import pytest
from selenium import webdriver

from pages.base_page import BasePage
from pages.login_page import LoginPage

import logging

from utils.logger_config import configure_logger

# это фикстура для SET-UP
# открытия Хрома
# переход на сайт
configure_logger()
logger = logging.getLogger(__name__)
@pytest.fixture(scope="function")
def driver():

    logger.info(f"Start driver")

    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://demowebshop.tricentis.com/")

    yield driver  # это встроенный механизм PyTest, который передает driver в тесты

    logger.info(f"End driver")

    driver.quit()  # это tear-down


# PyTest может использовать другую фикстуру как аргумент
# создадим фикстуру для того, чтобы работать
# под ЗАЛОГИНЕНЫМ пользователем:
@pytest.fixture
def authenticated_driver(driver):
    login_page = LoginPage(driver)

    logger.info(f"Logging in user")

    login_page.open_login_page()
    login_page.fill_in_email_field(BasePage.VALID_EMAIL)
    login_page.fill_in_password_field(BasePage.VALID_PASSWORD)
    login_page.click_login_button()

    return driver
