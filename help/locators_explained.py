"""
locators_explained.py — учебная шпаргалка по локаторам Selenium.

Основано на файле locators/css_selectors_and_xpath.py из этого проекта
и на реальной разметке страницы https://telranedu.pages.dev/login.

Файл можно просто читать, а можно запустить:
    python locators/locators_explained.py
Тогда откроется браузер, и все локаторы из примеров будут найдены на странице
(в консоли будет видно, что нашлось).

-------------------------------------------------------------------------------
1. ЧТО ТАКОЕ HTML-ЭЛЕМЕНТ: tag, атрибуты, текст
-------------------------------------------------------------------------------

Возьмём кнопку со страницы логина:

    <button type="submit" name="login">Login</button>
     ^^^^^^ ^^^^^^^^^^^^^ ^^^^^^^^^^^^ ^^^^^
     tag    атрибут type  атрибут name текст

    tag (тег)    — ТИП элемента: что это такое. button = кнопка,
                   input = поле ввода, a = ссылка, h1 = заголовок,
                   div = блок-контейнер, form = форма.
    атрибут      — дополнительное свойство в виде имя="значение".
                   Самые важные для поиска: id, class, name, placeholder, href.
    текст        — то, что написано между <tag> и </tag> ("Login").

Важные атрибуты:

    id     — уникальный идентификатор. На странице должен быть ОДИН элемент
             с таким id. Поэтому поиск по id — самый надёжный и быстрый.
             Пример: <div id="root" ...>

    class  — "стиль/группа" элемента. Один и тот же class может быть у многих
             элементов, и у одного элемента может быть несколько классов
             через пробел (class="btn btn-primary").
             Пример: <div class="container">

    name   — имя поля. Чаще всего встречается у input/button/select в формах:
             по name сервер понимает, какое значение пришло.
             Пример: <input name="email" placeholder="Email">

-------------------------------------------------------------------------------
2. РАЗМЕТКА СТРАНИЦЫ https://telranedu.pages.dev/login (упрощённо)
-------------------------------------------------------------------------------

<body>
  <div id="root" class="container">
    <div class="navbar-component_nav__1X_4m">          <- меню
      <h1>PHONEBOOK</h1>
      <a href="/home">HOME</a>
      <a href="/about">ABOUT</a>
      <a class="active" href="/login" aria-current="page">LOGIN</a>
    </div>
    <div>
      <div class="login_login__3EHKB">                <- блок с формой
        <form>
          <input name="email"    placeholder="Email">
          <input name="password" placeholder="Password">
          <br>
          <button type="submit" name="login">Login</button>
          <button type="submit" name="registration">Registration</button>
        </form>
      </div>
    </div>
  </div>
</body>

-------------------------------------------------------------------------------
3. СТРАТЕГИИ ПОИСКА (класс By)
-------------------------------------------------------------------------------

from selenium.webdriver.common.by import By

    By.ID                 — по атрибуту id
    By.NAME               — по атрибуту name
    By.CLASS_NAME         — по ОДНОМУ классу из атрибута class
    By.TAG_NAME           — по имени тега (div, input, a, h1 ...)
    By.LINK_TEXT          — ссылка <a> по ПОЛНОМУ видимому тексту
    By.PARTIAL_LINK_TEXT  — ссылка <a> по ЧАСТИ текста
    By.CSS_SELECTOR       — CSS-селектор (универсальный, быстрый)
    By.XPATH              — XPath (самый мощный: текст, родители, соседи)

В проекте используются: TAG_NAME, CLASS_NAME, ID, NAME, CSS_SELECTOR, XPATH.
LINK_TEXT и PARTIAL_LINK_TEXT в проекте пока нет — примеры добавлены ниже.

find_element(...)  -> возвращает ОДИН (первый найденный) элемент.
                      Если ничего не нашлось — ошибка NoSuchElementException.
find_elements(...) -> возвращает СПИСОК элементов.
                      Если ничего не нашлось — пустой список [], без ошибки.

-------------------------------------------------------------------------------
4. ШПАРГАЛКА: ОДНО И ТО ЖЕ ТРЕМЯ СПОСОБАМИ
-------------------------------------------------------------------------------

| Что ищем             | By.*                    | CSS_SELECTOR         | XPATH                      |
|----------------------|-------------------------|----------------------|----------------------------|
| тег                  | TAG_NAME, "h1"          | "h1"                 | "//h1"                     |
| id                   | ID, "root"              | "#root"              | "//*[@id='root']"          |
| class                | CLASS_NAME, "container" | ".container"         | "//*[@class='container']"  |
| name                 | NAME, "email"           | "[name='email']"     | "//*[@name='email']"       |
| тег + атрибут        | —                       | "input[name='email']"| "//input[@name='email']"   |
| текст                | LINK_TEXT (только <a>)  | — (CSS не умеет)     | "//*[text()='Login']"      |

Символы-подсказки:
    CSS:   #  = id,   .  = class,   [attr='value'] = любой атрибут,
           >  = прямой потомок (div>form),  пробел = потомок на любой глубине
    XPATH: // = искать на любом уровне вложенности,
           /  = прямой потомок,
           *  = любой тег,
           @  = атрибут (@id, @class, @name),
           .. = подняться к родителю
"""

from selenium import webdriver
from selenium.webdriver.common.by import By

URL = "https://telranedu.pages.dev/login"


def show(title, element):
    """Печатает, что нашлось: тег, текст и пару атрибутов."""
    print(f"{title:<45} -> <{element.tag_name}> "
          f"text='{element.text[:20]}' "
          f"id='{element.get_attribute('id')}' "
          f"class='{element.get_attribute('class')}' "
          f"name='{element.get_attribute('name')}'")


def by_tag_name(driver):
    # ===================== TAG_NAME =====================
    # Ищет по имени тега. На странице обычно много одинаковых тегов,
    # поэтому find_element вернёт ПЕРВЫЙ, а find_elements — все.
    h1 = driver.find_element(By.TAG_NAME, "h1")                # <h1>PHONEBOOK</h1>
    h1_css = driver.find_element(By.CSS_SELECTOR, "h1")         # то же через CSS
    h1_xpath = driver.find_element(By.XPATH, "//h1")            # то же через XPath
    show("TAG_NAME 'h1'", h1)

    first_input = driver.find_element(By.TAG_NAME, "input")    # первое поле — Email
    show("TAG_NAME 'input' (первый)", first_input)

    links = driver.find_elements(By.TAG_NAME, "a")              # все ссылки меню
    print(f"{'TAG_NAME a (find_elements)':<45} -> найдено {len(links)} шт.:",
          [a.text for a in links])                              # HOME, ABOUT, LOGIN


def by_id(driver):
    # ===================== ID =====================
    # id уникален -> самый надёжный локатор. В CSS id пишется через #.
    root = driver.find_element(By.ID, "root")
    root_css = driver.find_element(By.CSS_SELECTOR, "#root")
    root_xpath = driver.find_element(By.XPATH, "//*[@id='root']")
    show("ID 'root'", root)

    # find_elements по id обычно вернёт список из 1 элемента
    print(f"{'ID root (find_elements)':<45} -> {len(driver.find_elements(By.ID, 'root'))} шт.")


def by_class_name(driver):
    # ===================== CLASS_NAME =====================
    # В CLASS_NAME передаётся ОДИН класс, без точки и без пробелов.
    # В CSS класс пишется через точку.
    container = driver.find_element(By.CLASS_NAME, "container")
    container_css = driver.find_element(By.CSS_SELECTOR, ".container")
    # В XPath @class='...' сравнивает ВСЮ строку атрибута class целиком
    container_xpath = driver.find_element(By.XPATH, "//div[@class='container']")
    show("CLASS_NAME 'container'", container)

    navbar = driver.find_element(By.CLASS_NAME, "navbar-component_nav__1X_4m")
    show("CLASS_NAME navbar", navbar)

    form_block = driver.find_element(By.CSS_SELECTOR, ".login_login__3EHKB")
    show("CSS '.login_login__3EHKB'", form_block)

    # Внимание: классы вида login_login__3EHKB сгенерированы сборщиком (CSS Modules).
    # Хвост "__3EHKB" может поменяться после новой сборки сайта, поэтому
    # надёжнее искать по началу: [class^='login_login'] (см. by_partial_attribute).

    # Ссылка LOGIN имеет class="active" — так меню показывает текущую страницу
    active = driver.find_element(By.CLASS_NAME, "active")
    show("CLASS_NAME 'active'", active)


def by_name(driver):
    # ===================== NAME =====================
    # Атрибут name — у полей формы и кнопок на этой странице он есть всегда.
    email = driver.find_element(By.NAME, "email")
    password = driver.find_element(By.NAME, "password")
    login_btn = driver.find_element(By.NAME, "login")
    reg_btn = driver.find_element(By.NAME, "registration")
    show("NAME 'email'", email)
    show("NAME 'password'", password)
    show("NAME 'login'", login_btn)
    show("NAME 'registration'", reg_btn)

    # То же через CSS и XPath
    email_css = driver.find_element(By.CSS_SELECTOR, "[name='email']")
    email_xpath = driver.find_element(By.XPATH, "//*[@name='email']")


def by_attribute(driver):
    # ===================== ЛЮБОЙ АТРИБУТ (CSS / XPATH) =====================
    # Для атрибутов, у которых нет своего By (placeholder, href, type ...),
    # используются CSS [attr='value'] или XPath [@attr='value'].
    email_by_placeholder = driver.find_element(By.CSS_SELECTOR, "[placeholder='Email']")
    email_by_placeholder_x = driver.find_element(By.XPATH, "//*[@placeholder='Email']")
    show("CSS [placeholder='Email']", email_by_placeholder)

    home = driver.find_element(By.CSS_SELECTOR, "[href='/home']")
    home_x = driver.find_element(By.XPATH, "//*[@href='/home']")
    show("CSS [href='/home']", home)

    # Тег + атрибут — точнее, чем просто атрибут
    email_css = driver.find_element(By.CSS_SELECTOR, "input[name='email']")
    email_x = driver.find_element(By.XPATH, "//input[@name='email']")
    show("CSS input[name='email']", email_css)

    # Две кнопки с type="submit" -> find_elements вернёт обе
    submits = driver.find_elements(By.CSS_SELECTOR, "button[type='submit']")
    print(f"{'CSS button[type=submit] (find_elements)':<45} -> {len(submits)} шт.")

    # AND / OR в XPath
    root_and = driver.find_element(By.XPATH, "//*[@id='root' and @class='container']")
    show("XPATH id AND class", root_and)
    buttons_or = driver.find_elements(By.XPATH, "//button[@name='login' or @name='registration']")
    print(f"{'XPATH name=login OR name=registration':<45} -> {len(buttons_or)} шт.")


def by_partial_attribute(driver):
    # ===================== ЧАСТЬ ЗНАЧЕНИЯ АТРИБУТА (CSS) =====================
    # class="login_login__3EHKB"
    #   ^=  начинается с
    #   $=  заканчивается на
    #   *=  содержит
    starts = driver.find_element(By.CSS_SELECTOR, "[class^='login']")
    ends = driver.find_element(By.CSS_SELECTOR, "[class$='3EHKB']")
    contains = driver.find_element(By.CSS_SELECTOR, "[class*='login_']")
    show("CSS [class^='login']", starts)
    show("CSS [class$='3EHKB']", ends)
    show("CSS [class*='login_']", contains)

    # В XPath аналог "содержит" — contains(), "начинается с" — starts-with()
    contains_x = driver.find_element(By.XPATH, "//*[contains(@class, 'login_')]")
    starts_x = driver.find_element(By.XPATH, "//*[starts-with(@class, 'navbar')]")
    show("XPATH starts-with(@class,'navbar')", starts_x)


def by_text(driver):
    # ===================== ПО ТЕКСТУ =====================
    # CSS не умеет искать по тексту. Есть два варианта:

    # 1) LINK_TEXT / PARTIAL_LINK_TEXT — только для ссылок <a>
    home = driver.find_element(By.LINK_TEXT, "HOME")            # полный текст
    about = driver.find_element(By.PARTIAL_LINK_TEXT, "ABO")    # часть текста
    show("LINK_TEXT 'HOME'", home)
    show("PARTIAL_LINK_TEXT 'ABO'", about)

    # 2) XPath text() — для любого тега
    login_btn = driver.find_element(By.XPATH, "//*[text()='Login']")
    reg_btn = driver.find_element(By.XPATH, "//button[text()='Registration']")
    reg_part = driver.find_element(By.XPATH, "//*[contains(text(),'Regist')]")
    show("XPATH text()='Login'", login_btn)
    show("XPATH contains(text(),'Regist')", reg_part)

    # Учтите регистр: "LOGIN" (ссылка в меню) и "Login" (кнопка) — разные элементы!
    login_link = driver.find_element(By.XPATH, "//a[text()='LOGIN']")
    show("XPATH //a[text()='LOGIN']", login_link)


def by_hierarchy(driver):
    # ===================== ИЕРАРХИЯ: потомки, родители, соседи =====================
    # Прямые потомки:  CSS  "div>form>input"   XPath  "//div/form/input"
    # Любая глубина:   CSS  "#root input"      XPath  "//*[@id='root']//input"
    inputs_css = driver.find_elements(By.CSS_SELECTOR, "form>input")
    inputs_x = driver.find_elements(By.XPATH, "//form/input")
    print(f"{'CSS form>input':<45} -> {len(inputs_css)} шт.")

    # Индекс в XPath начинается с 1 (в Python с 0!)
    password = driver.find_element(By.XPATH, "//form/input[2]")
    show("XPATH //form/input[2]", password)

    # Подняться к родителю — только XPath
    parent = driver.find_element(By.XPATH, "//h1/..")                  # родитель h1
    parent_axis = driver.find_element(By.XPATH, "//h1/parent::div")    # то же через ось
    show("XPATH //h1/..", parent)

    # Предки (ancestor) — все уровни вверх
    root = driver.find_element(By.XPATH, "//h1/ancestor::div[@id='root']")
    show("XPATH //h1/ancestor::div[@id='root']", root)
    ancestors = driver.find_elements(By.XPATH, "//h1/ancestor::*")
    print(f"{'XPATH //h1/ancestor::*':<45} ->", [a.tag_name for a in ancestors])

    # Соседи (sibling) — элементы на том же уровне
    after_h1 = driver.find_elements(By.XPATH, "//h1/following-sibling::a")
    print(f"{'XPATH //h1/following-sibling::a':<45} ->", [a.text for a in after_h1])
    # preceding-sibling::a[1] — ближайший сосед ПЕРЕД элементом
    before_login = driver.find_element(By.XPATH, "//a[@href='/login']/preceding-sibling::a[1]")
    show("XPATH preceding-sibling::a[1]", before_login)                # ABOUT


# -----------------------------------------------------------------------------
# 5. КАКОЙ ЛОКАТОР ВЫБИРАТЬ (от лучшего к худшему)
# -----------------------------------------------------------------------------
#   1. ID              — уникальный и быстрый
#   2. NAME            — для полей формы (email, password, login)
#   3. CSS_SELECTOR    — короткий и быстрый, умеет атрибуты и вложенность
#   4. XPATH           — когда нужен текст, родитель или сосед
#   5. CLASS_NAME / TAG_NAME — только если класс/тег уникален на странице
#
#   Избегайте длинных абсолютных путей вроде /html/body/div/div[2]/div/form/input[1]:
#   при малейшем изменении вёрстки они ломаются.
#
#   Проверить локатор вручную можно в браузере: F12 -> Elements -> Ctrl+F
#   и вставить туда CSS-селектор или XPath.


if __name__ == "__main__":
    driver = webdriver.Chrome()
    try:
        driver.get(URL)
        driver.implicitly_wait(5)  # ждать появления элементов до 5 секунд

        by_tag_name(driver)
        by_id(driver)
        by_class_name(driver)
        by_name(driver)
        by_attribute(driver)
        by_partial_attribute(driver)
        by_text(driver)
        by_hierarchy(driver)

        input("Press [Enter] to close browser ")
    finally:
        driver.quit()
