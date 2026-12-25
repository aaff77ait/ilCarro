from dataclasses import dataclass, field


# class UserRegistration:
    # это КОНСТРУКТОР
    # используется в OBJ-TEST ("\tests\test_registration_obj.py")
    # добавить -- pip install faker
    # обновить требования -- pip freeze > requirements.txt
    # показать версию фейкера -- pip show faker
    # *** Видео 15/12 01:40:00 -- это класс ничего не делает, просто хранит эти данные
    # def __init__(self, first_name, last_name, email, password, confirm_password):
    #     self.first_name = first_name
    #     self.last_name = last_name
    #     self.email = email
    #     self.password = password
    #     self.confirm_password = confirm_password

    # создадим класс данных
@dataclass
class UserRegistration:
    first_name: str
    last_name: str
    email: str
    password: str = field(repr=False) # защищает от попадания пароля в логи
    confirm_password: str = field(repr=False) # защищает от попадания пароля в логи

    # Python console: starting.
    # Python
    # from models.user import UserRegistration
    # u = UserRegistration(first_name="Alex", last_name="Bobik", email="aaff77@mail.ru", password="QWE123qwe", confirm_password="QWE123qwe")
    # print(u)
    # UserRegistration(first_name='Alex', last_name='Bobik', email='aaff77@mail.ru')