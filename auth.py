from models import User
import json

def registration():
    fullname = input("Введите фамилию и имя в формате '[фамилия] [имя]': ")
    username = input("Введите никнейм (диапазон длины от 2 до 15): ")
    email = input("Введите почту email: ")
    password = input("Введите пароль (диапазон длины от 5 до 20): ")
    phone_number = input("Введите номер телефона в формате +7XXXXXXXXXX: ")

    user = User(fullname, username, password, email, phone_number)

    json_string = json.dumps(user.__dict__, ensure_ascii=False)
    print(json_string)

    # Запись в файл
    with open('data/users.json', 'w', encoding='utf-8') as file:
        json.dump(user.__dict__, file, ensure_ascii=False)
        # json.dump(data, file, ensure_ascii=False, indent=4)

registration()
