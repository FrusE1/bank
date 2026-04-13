import re
import hashlib
import json

from models import Account, Transaction
from typing import Dict


def is_valid_phone_number(phone_number: str) -> bool:
    return bool(re.match(r'^\+7\d{10}$', phone_number))


def is_valid_email(email: str) -> bool:
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))


def is_valid_lenght(elem: str, min_lenght: int, max_lenght: int) -> bool:
    return len(elem) >= min_lenght and len(elem) <= max_lenght


def is_valid_fullname(fullname: str) -> bool:
    pattern = r'^[А-ЯЁ][а-яё]+\s[А-ЯЁ][а-яё]+$'

    fullname = fullname.strip()

    if not re.match(pattern, fullname):
        return False

    return True


def verify_password(hash_pasword: str, password: str) -> bool:

    salt, hash_value = hash_pasword.split(':')
    salted_password = password + salt
    calculated_hash = hashlib.sha256(salted_password.encode()).hexdigest()

    return calculated_hash == hash_value


def get_id(path: str, id: str = "-1") -> str:
    if  id == "-1":
        with open(path, 'r', encoding='utf-8') as file:
            data = json.load(file)
        key = next(iter(data))
        if len(data[key]) == 0:
            return "1"
        else:
            return data[next(iter(data))][-1]["id"] + 1
    else:
        return id


def transfer_funds(sender: Dict, recipient_id: str, amount, description: str) -> None:
    with open("data/accounts.json", "r", encoding="utf-8") as f:
        accounts = json.load(f)
        for account in accounts:
            if account["id"] == recipient_id:
                transaction = Transaction()


def register_data(path: str, new_data: Dict) -> None:
    with open(path, "r", encoding="utf-8") as f:
        json_data = json.load(f)

    key = next(iter(json_data))
    json_data[key].append(new_data)

    with open(path, 'w', encoding='utf-8') as f:
        json.dump(json_data, f, ensure_ascii=False, indent = 2)


def update_data(path: str, new_data: Dict) -> None:

    with open(path, "r", encoding="utf-8") as f:
        json_data = json.load(f)

    key = next(iter(json_data))

    for n in range(len(json_data[key])):
        if json_data[key][n]["id"] == new_data['id']:
            json_data[key][n] = new_data

    with open(path, 'w', encoding='utf-8') as f:
        json.dump(json_data, f, ensure_ascii=False, indent = 2)
