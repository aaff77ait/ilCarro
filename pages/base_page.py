from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # здесь создаем УНИВЕРСАЛЬНЫЕ методы для
    # find / fill / click
    # чтобы переиспользовать эти методы на остальных страницах

    def find(self, locator):
        return self.wait.until(expected_conditions.visibility_of_element_located(locator))
        # * -- распаковка кортежа (все элементы передвигаются исключительно по имени)

    def click(self, locator):
        self.wait.until(expected_conditions.element_to_be_clickable(locator)).click()

    def fill(self, locator, text):
        field = self.find(locator)
        field.clear()
        field.send_keys(text)


