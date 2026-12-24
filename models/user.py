class UserRegistration:
    # это КОНСТРУКТОР
    # используется в OBJ-TEST ("\tests\test_registration_obj.py")
    # добавить -- pip install faker
    # обновить требования -- pip freeze > requirements.txt
    # показать версию фейкера -- pip show faker
    def __init__(self, first_name, last_name, email, password, confirm_password):
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.password = password
        self.confirm_password = confirm_password

# class UserLogin:
#     def __init__(self, email, password):
#         self.email = email
#         self.password = password