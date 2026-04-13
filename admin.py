from typing import Callable

from models import Account, ClickableText
import json

from utils import register_data


def log_in_account(user_id: str) -> None:
    is_logged_in = False
    with open('data/accounts.json', 'r', encoding='utf-8') as file:
        data = json.load(file)
    for user_account in data['accounts']:
        if user_account['user_id'] == user_id:
            account = Account(**user_account)
            operation(account)
            is_logged_in = True
    if not is_logged_in:
        print("Счет не найден")
        return


def create_account(user_id: str) -> None:
    account = Account(user_id)

    register_data("data/accounts.json", account.__dict__)

def operation(account) -> None:
    menu = ClickableText()
    menu.add("Пополнить счет", deposit_funds, account.deposit_funds)
    menu.add("Снять средства", withdraw_funds, account.withdraw_funds)
    menu.add("Перевести средства", transfer_funds, account.transfer_funds)
    menu.wait_for_click()

def deposit_funds(func: Callable) -> None:
    amount = input("Введите сумму, которую хотите пополнить: ")
    func(amount)

def withdraw_funds(func: Callable) -> None:
    amount = input("Введите сумму, которую хотите снять: ")
    func(amount)

def transfer_funds(func: Callable) -> None:
    amount = input("Введите сумму, которую хотите перевести: ")
    recipient_number = input("Кому хотите перевести средства (номер телефона): ")
    description = input("Сообщение получателю: ")

    with open("data/accounts.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    key = next(iter(data))

    for account in data[key]:
        account[]

