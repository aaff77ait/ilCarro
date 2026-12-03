"""
1. Создайте репозиторий IlCarro на GitHub. +
2. Склонируйте репозиторий и откройте его в PyCharm. +
3. Откройте сайт IlCarro. Вручную пройдите сценарий входа в аккаунт
и запишите локаторы элементов, с которыми взаимодействуете на каждом шаге.
4. Для каждого элемента укажите его название, стратегию поиска и значение локатора.
Итого:
К следующему уроку подготовьте репозиторий и список локаторов.
Шаги автотеста для входа в аккаунт опишем после следующего урока.
"""
import driver
from selenium.webdriver.common.by import By

link_login = driver.find_element(By.XPATH, "//a[@href='/login' and normalize-space()='Log in']")
input_box_email = driver.find_element(By.CSS_SELECTOR, "input[name='username'][type='email']")
input_box_password = driver.find_element(By.CSS_SELECTOR, "input[name='password'][type='password']")
btn_yalla = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
btn_ok_on_success_dialog = driver.find_element(By.XPATH, "//a[text()='OK'] | //button[text()='OK']")