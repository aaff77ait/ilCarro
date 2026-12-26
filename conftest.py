import re
from pathlib import Path
from datetime import datetime

import pytest
from selenium import webdriver
from selenium.webdriver.support.event_firing_webdriver import EventFiringWebDriver

from pages.base_page import BasePage
from pages.login_page import LoginPage

import logging

from utils.logger_config import configure_logger
from utils.selenium_listener import SeleniumEventListener

# это фикстура для SET-UP
# открытия Хрома
# переход на сайт
configure_logger()
logger = logging.getLogger(__name__)
SCREENSHOTS_DIR = Path(__file__).parent / "screenshots"


@pytest.fixture(scope="function")
def driver():
    logger.info(f"Start driver")

    # *** PyTest отслеживает каждую из трех фаз отдельно
    # *** (и может сказать, КАК успешно прошла каждая из фаз):
    # *** SET-UP - идет до yield
    # *** CALL - вызов теста (см файлы test_***)
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://demowebshop.tricentis.com/")

    # yield driver
    # это встроенный механизм PyTest, который передает driver в тесты
    # заменяем на то, что ниже, чтобы читать данные из "utils\selenium_listener.py"

    yield EventFiringWebDriver(driver, SeleniumEventListener())
    # это wrapper работает как драйвер,
    # но и передает Selenium AbstractEventListener событие для логирования
    # SeleniumEventListener -- это класс
    # SeleniumEventListener() -- это создание ЭКЗЕМПЛЯРА этого класса

    # *** TEAR-DOWN - возврат управления фикстуре после теста (псоле yield)
    logger.info(f"End driver")
    driver.quit()  # это tear-down


# Создаем отдельную функцию для перехвата информации
# о статусе выполнения каждой из фаз
# (ИМЯ функции ЗАРЕЗЕРВИРОВАННО):
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    setattr(item, "rep_" + report.when, report)


@pytest.fixture(autouse=True)
def save_screenshot_on_failure(request, driver):
    yield
    # передача управления тесту

    setup_report = getattr(request.node, "rep_setUp", None)
    call_report = getattr(request.node, "rep_call", None)
    failed = (setup_report and setup_report.failed) or (call_report and call_report.failed)

    # если тест не упал - выходить из функции (не создавать скриншот)
    if not failed:
        return

    SCREENSHOTS_DIR.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    safe_test_name = re.sub(r'[<>:"/\|?*"]', '_', request.node.name)
    filename = f"{safe_test_name}_{timestamp}.png"
    screenshot_path = SCREENSHOTS_DIR / filename

    logger.error("Test failed: %s", request.node.nodeid)
    if driver.save_screenshot(str(screenshot_path)):
        logger.info(f"Screenshot saved: %s", screenshot_path)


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
