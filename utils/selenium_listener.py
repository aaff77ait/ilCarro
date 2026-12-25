import logging

from selenium.common import NoSuchElementException, StaleElementReferenceException
from selenium.webdriver.support.abstract_event_listener import AbstractEventListener

# Видео 16 Декабря, 00:20:00 +
logger = logging.getLogger(__name__)

class SeleniumEventListener(AbstractEventListener):

    def before_find(self, by, value, driver) -> None:
        logger.debug("Webdriver find: by=%s, value=%s", by, value)
        super().before_find(by, value, driver)

    def before_click(self, element, driver) -> None:
        logger.debug("Webdriver click")
        super().before_click(element, driver)

    def after_change_value_of(self, element, driver) -> None:
        logger.debug("Webdriver change_value_of")
        super().after_change_value_of(element, driver)


    def on_exception(self, exception, driver) -> None:
        if isinstance(exception, (NoSuchElementException, StaleElementReferenceException)):
            logger.debug("Webdriver retry exception: %s", type(exception).__name__)
        else:
            logger.error("Webdriver exception: %s: %s", type(exception).__name__, exception)
        super().on_exception(exception, driver)

    """
    Это не настоящая ошибка теста, а «шум» от связки WebDriverWait + EventFiringWebDriver.
    =====================================================================================
    Почему это происходит
    ---------------------
    Смотрите на порядок строк в обоих тестах (test_add_to_shopping_cart и test_delete_from_shopping_cart):
    
    1 - "Clicking BTN - Add To Shopping Cart" — запускает переход на страницу товара.
    2 - "Filling In Recipient Name Field" — сразу вызывает self.find(...), 
         внутри которого работает WebDriverWait(..., 10).until(expected_conditions.visibility_of_element_located(...)).
    3 - На первой попытке (через доли секунды) новая страница ещё не успела отрисоваться, 
        и driver.find_element(...) выбрасывает NoSuchElementException.
    4 - Так как драйвер обёрнут в EventFiringWebDriver(driver, SeleniumEventListener()) в conftest.py, 
        слушатель перехватывает каждое исключение, даже штатное, 
        и в selenium_listener.py пишет ERROR - Webdriver exception.
    5 - WebDriverWait спокойно перехватывает это исключение, ждёт ~0.5 сек, 
        повторяет поиск (видно по времени: 21:40:12 → 21:40:13 и 21:40:18 → 21:40:19), 
        находит поле — и тест успешно проходит.
    """
