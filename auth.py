from admin import create_account, log_in_account
from models import User, ClickableText
import json

from utils import verify_password


def registration() -> None:
    fullname = input("Введите фамилию и имя в формате '[фамилия] [имя]': ")
    username = input("Введите никнейм (диапазон длины от 2 до 15): ")
    email = input("Введите почту email: ")
    password = input("Введите пароль (диапазон длины от 5 до 20): ")
    phone_number = input("Введите номер телефона в формате +7XXXXXXXXXX: ")

    user = User(fullname, username, password, email, phone_number)

    with open('data/users.json', 'r', encoding='utf-8') as file:
        data = json.load(file)

    data['users'].append(user.__dict__)

    with open('data/users.json', 'w', encoding='utf-8') as file:
        json.dump(data, file, ensure_ascii=False, indent = 2)

    menu = ClickableText()
    menu.add("Открыть счет", create_account, user.id)
    menu.wait_for_click()


def login() -> None:
    email = input("Введите логин (почта): ")
    password = input("Введите пароль: ")

    with open('data/users.json', 'r', encoding='utf-8') as file:
        users = json.load(file)

    for user in users['users']:
        if user['_email'] == email:
            if verify_password(user['_password'], password):
                menu = ClickableText()
                menu.add("Открыть счет", create_account, user['id'])
                menu.add("Войти в свой счет", log_in_account, user['id'])
                menu.wait_for_click()
