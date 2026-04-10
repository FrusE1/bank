from models import Account
import json

def account():

    pass

def create_account(user_id: str) -> None:
    account = Account(user_id)

    with open('data/accounts.json', 'r', encoding='utf-8') as file:
        data = json.load(file)

    data["accounts"].append(account.__dict__)

    with open('data/accounts.json', 'w', encoding='utf-8') as file:
        json.dump(data, file, ensure_ascii=False, indent = 2)