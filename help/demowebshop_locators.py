"""
demowebshop_locators.py — локаторы для https://demowebshop.tricentis.com/

Все локаторы проверены на реальной странице (29.11.2026).
find_element  -> один элемент (первый найденный)
find_elements -> список всех найденных элементов
"""

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://demowebshop.tricentis.com/")


# =============================================================================
# ЗАДАНИЕ 1. 10 локаторов By.TAG_NAME и 10 By.CSS_SELECTOR
# =============================================================================

# ---------- By.TAG_NAME (поиск по названию тега) ----------
title_tag = driver.find_element(By.TAG_NAME, "title")          # <title>Demo Web Shop</title>
form_tag = driver.find_element(By.TAG_NAME, "form")            # форма поиска (на странице одна)
all_links = driver.find_elements(By.TAG_NAME, "a")             # все ссылки
all_images = driver.find_elements(By.TAG_NAME, "img")          # все картинки
all_inputs = driver.find_elements(By.TAG_NAME, "input")        # все поля и кнопки input
all_lists = driver.find_elements(By.TAG_NAME, "ul")            # все списки
all_list_items = driver.find_elements(By.TAG_NAME, "li")       # все пункты списков
all_h2 = driver.find_elements(By.TAG_NAME, "h2")               # заголовки товаров
all_strong = driver.find_elements(By.TAG_NAME, "strong")       # заголовки блоков (Categories, Newsletter...)
all_labels = driver.find_elements(By.TAG_NAME, "label")        # подписи вариантов в опросе

# ---------- By.CSS_SELECTOR (комбинации тег / .класс / #id / вложенность) ----------
logo_img = driver.find_element(By.CSS_SELECTOR, ".header-logo a img")             # логотип
login_link_css = driver.find_element(By.CSS_SELECTOR, ".header-links .ico-login")  # ссылка Log in
search_form = driver.find_element(By.CSS_SELECTOR, ".search-box form")             # форма поиска
search_input_css = driver.find_element(By.CSS_SELECTOR, "#small-searchterms")      # поле поиска
top_menu_links = driver.find_elements(By.CSS_SELECTOR, "ul.top-menu > li > a")     # 7 пунктов верхнего меню
category_links = driver.find_elements(By.CSS_SELECTOR, ".block-category-navigation .list li a")  # категории слева
product_boxes = driver.find_elements(By.CSS_SELECTOR, ".product-grid .item-box")   # 6 карточек товаров
product_names = driver.find_elements(By.CSS_SELECTOR, ".product-item .product-title a")  # названия товаров
product_prices = driver.find_elements(By.CSS_SELECTOR, ".prices .actual-price")    # цены товаров
poll_options = driver.find_elements(By.CSS_SELECTOR, "#poll-block-1 .poll-options li")  # варианты опроса


# =============================================================================
# ЗАДАНИЕ 2. По 10 локаторов: CLASS_NAME, ID, атрибуты (CSS), NAME, XPATH
# =============================================================================

# ---------- By.CLASS_NAME (только ОДИН класс, без точки и пробелов) ----------
header_logo = driver.find_element(By.CLASS_NAME, "header-logo")        # блок с логотипом
register_link = driver.find_element(By.CLASS_NAME, "ico-register")     # ссылка Register
login_link = driver.find_element(By.CLASS_NAME, "ico-login")           # ссылка Log in
cart_link = driver.find_element(By.CLASS_NAME, "ico-cart")             # ссылка Shopping cart
cart_qty = driver.find_element(By.CLASS_NAME, "cart-qty")              # счётчик корзины (0)
search_box_text = driver.find_element(By.CLASS_NAME, "search-box-text")  # поле поиска
top_menu = driver.find_element(By.CLASS_NAME, "top-menu")              # верхнее меню
newsletter_block = driver.find_element(By.CLASS_NAME, "block-newsletter")  # блок подписки
products = driver.find_elements(By.CLASS_NAME, "product-item")         # все товары
footer = driver.find_element(By.CLASS_NAME, "footer")                  # подвал сайта

# ---------- By.ID (id уникален — самый надёжный способ) ----------
search_input = driver.find_element(By.ID, "small-searchterms")         # поле поиска
top_cart_link = driver.find_element(By.ID, "topcartlink")              # пункт "Shopping cart"
flyout_cart = driver.find_element(By.ID, "flyout-cart")                # выпадающая мини-корзина
bar_notification = driver.find_element(By.ID, "bar-notification")      # всплывающее уведомление
newsletter_email = driver.find_element(By.ID, "newsletter-email")      # поле email подписки
subscribe_button = driver.find_element(By.ID, "newsletter-subscribe-button")  # кнопка Subscribe
poll_block = driver.find_element(By.ID, "poll-block-1")                # блок опроса
poll_answer_excellent = driver.find_element(By.ID, "pollanswers-1")    # радиокнопка Excellent
vote_button = driver.find_element(By.ID, "vote-poll-1")                # кнопка Vote
slider = driver.find_element(By.ID, "nivo-slider")                     # слайдер с баннерами

# ---------- Атрибуты в CSS: [атрибут='значение'] ----------
#   =  точное совпадение,  ^=  начинается с,  *=  содержит,  $=  заканчивается на
register_by_href = driver.find_element(By.CSS_SELECTOR, "a[href='/register']")
login_by_href = driver.find_element(By.CSS_SELECTOR, "a[href='/login']")
cart_by_href = driver.find_element(By.CSS_SELECTOR, "a[href='/cart']")
search_by_name_attr = driver.find_element(By.CSS_SELECTOR, "input[name='q']")
search_button = driver.find_element(By.CSS_SELECTOR, "input[value='Search']")
logo_by_alt = driver.find_element(By.CSS_SELECTOR, "img[alt='Tricentis Demo Web Shop']")
vote_by_attrs = driver.find_element(By.CSS_SELECTOR, "input[type='button'][value='Vote']")  # два атрибута сразу
radio_buttons = driver.find_elements(By.CSS_SELECTOR, "input[type='radio']")       # 4 варианта опроса
add_to_cart_buttons = driver.find_elements(By.CSS_SELECTOR, "input[value='Add to cart']")  # 6 кнопок
build_your_links = driver.find_elements(By.CSS_SELECTOR, "a[href^='/build-your']")  # href начинается с /build-your
computer_links = driver.find_elements(By.CSS_SELECTOR, "a[href*='computer']")      # href содержит computer
books_links = driver.find_elements(By.CSS_SELECTOR, "a[href$='/books']")           # href заканчивается на /books

# ---------- By.XPATH ----------
login_xpath = driver.find_element(By.XPATH, "//a[text()='Log in']")                       # по тексту
register_xpath = driver.find_element(By.XPATH, "//a[@class='ico-register']")              # по атрибуту class
search_xpath = driver.find_element(By.XPATH, "//input[@id='small-searchterms']")          # по id
cart_label_xpath = driver.find_element(By.XPATH, "//span[@class='cart-label' and text()='Shopping cart']")  # and
laptop_xpath = driver.find_element(By.XPATH, "//h2[@class='product-title']/a[contains(text(),'Laptop')]")  # contains
categories_title = driver.find_element(By.XPATH, "//strong[text()='Categories']")          # заголовок блока
poll_label_xpath = driver.find_element(By.XPATH, "//label[@for='pollanswers-1']")          # подпись Excellent
contact_us_xpath = driver.find_element(By.XPATH, "//div[@class='footer']//a[text()='Contact us']")  # // = где угодно внутри
menu_links_xpath = driver.find_elements(By.XPATH, "//ul[@class='top-menu']/li/a")          # / = прямой потомок
poll_labels_xpath = driver.find_elements(By.XPATH, "//input[@type='radio']/following-sibling::label")  # соседний элемент

# ---------- By.NAME (атрибут name) ----------
# На главной странице мало элементов с name, поэтому часть берём со страницы регистрации.
search_by_name = driver.find_element(By.NAME, "q")                      # поле поиска
newsletter_by_name = driver.find_element(By.NAME, "NewsletterEmail")    # поле email подписки
poll_radios_by_name = driver.find_elements(By.NAME, "pollanswers-1")    # 4 радиокнопки опроса (общий name)
meta_description = driver.find_element(By.NAME, "description")         # <meta name="description">
meta_keywords = driver.find_element(By.NAME, "keywords")               # <meta name="keywords">

driver.get("https://demowebshop.tricentis.com/register")

gender_radios = driver.find_elements(By.NAME, "Gender")                 # Male / Female
first_name = driver.find_element(By.NAME, "FirstName")                  # поле First name
last_name = driver.find_element(By.NAME, "LastName")                    # поле Last name
confirm_password = driver.find_element(By.NAME, "ConfirmPassword")      # поле Confirm password
register_button = driver.find_element(By.NAME, "register-button")       # кнопка Register

driver.quit()
