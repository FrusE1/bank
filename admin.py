from models import Account, ClickableText
import json

def log_in_account(user_id: str) -> None:
    with open('data/accounts.json', 'r', encoding='utf-8') as file:
        data = json.load(file)
    for user_account in data['accounts']:
        if user_account['user_id'] == user_id:
            account = Account(**user_account)
            print(account.id)
            print(user_account["id"])
            print(account.balance)
            print(user_account["balance"])
            # menu = ClickableText()
            # menu.add("Пополнить счет", create_account, user["id"])
            # menu.wait_for_click()


def create_account(user_id: str) -> None:
    account = Account(user_id)

    with open('data/accounts.json', 'r', encoding='utf-8') as file:
        data = json.load(file)

    data['accounts'].append(account.__dict__)

    with open('data/accounts.json', 'w', encoding='utf-8') as file:
        json.dump(data, file, ensure_ascii=False, indent = 2)