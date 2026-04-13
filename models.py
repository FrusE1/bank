from datetime import datetime
import hashlib
import secrets
from typing import Callable
from dataclasses import dataclass
from typing import List

from utils import is_valid_phone_number, is_valid_email, is_valid_lenght, is_valid_fullname, get_id, transfer_funds


class ValidationError(Exception):
    pass

class User:
    # _counter_file = "user_counter.txt"

    # @classmethod
    # def _get_next_id(cls):
    #     if os.path.exists(cls._counter_file):
    #         try:
    #             with open(cls._counter_file, 'r') as f:
    #                 current = int(f.read().strip())
    #         except (ValueError, IOError):
    #             current = 0
    #     else:
    #         current = 0
    #
    #     next_id = current + 1
    #     with open(cls._counter_file, 'w') as f:
    #         f.write(str(next_id))
    #
    #     return next_id

    def __init__(
            self,
            fullname: str,
            username: str,
            password: str,
            email: str,
            phone_number: str,
            id: str = "-1",
            created_at = ""
    ) -> None:
        self.id = id
        self._fullname = fullname
        self._username = username
        self._created_at = created_at
        self._password = password
        self._email = email
        self._phone_number = phone_number

    def __str__(self) -> str:
        return self.fullname

    def _hash_password(self, password: str) -> str:
        salt = secrets.token_hex(16)
        salted_password = password + salt
        password_hash = hashlib.sha256(salted_password.encode()).hexdigest()

        return f"{salt}:{password_hash}"

    @property
    def id(self):
        return self._id

    @id.setter
    def id(self, value: str = "-1") -> None:
        self._id = get_id('data/users.json', value)

    @property
    def phone_number(self):
        return self._phone_number

    @phone_number.setter
    def phone_number(self, value: str) -> None:
        if is_valid_phone_number(value):
            self._phone_number = value
        else:
            raise ValidationError("Номер должен быть в формате +7XXXXXXXXXX")

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value: str) -> None:
        if is_valid_email(value):
            self._email = value
        else:
            raise ValidationError("Неверно введен email")

    @property
    def password(self):
        return self._password

    @password.setter
    def password(self, value: str) -> None:
        if is_valid_lenght(value, 5, 20):
            self._password = self._hash_password(value)
        else:
            raise ValidationError("Длина пароля меньше 5 или больше 20")

    @property
    def username(self):
        return self._username

    @username.setter
    def username(self, value: str) -> None:
        if is_valid_lenght(value, 2, 15):
            self._username = value
        else:
            raise ValidationError("Длина никнейма меньше 2 или больше 15")

    @property
    def fullname(self):
        return self._fullname

    @fullname.setter
    def fullname(self, value: str) -> None:
        if is_valid_fullname(value):
            self._fullname = value
        else:
            raise ValidationError("Неверный формат. Пример: Иванов Иван")

    @property
    def created_at(self):
        return self._created_at

    @created_at.setter
    def created_at(self, value: str) -> None:
        if value == "":
            self._created_at = datetime.now().isoformat()
        else:
            self._created_at = value

class Account:
    # VALID_CURRENCIES = {"RUB", "USD", "YUN"}

    _counter_file = "account_counter.txt"

    def __init__(
            self,
            user_id: str,
            phone_numbers: List[str],
            # currency: str = "RUB",
            id: str = "-1",
            balance: float = 0,
            created_at: str = ""
    ) -> None:
        self.id = id
        self.user_id = user_id
        self.balance = balance
        self._phone_numbers = phone_numbers
        # self.currency = currency
        self._created_at = created_at

    @property
    def id(self):
        return self._id

    @id.setter
    def id(self, value: str = "-1") -> None:
        self._id = get_id('data/accounts.json', value)

    @property
    def created_at(self):
        return self._created_at

    @created_at.setter
    def created_at(self, value: str) -> None:
        if value == "":
            self._created_at = datetime.now().isoformat()
        else:
            self._created_at = value

    @property
    def phone_numbers(self):
        return self._phone_numbers

    @phone_numbers.setter
    def phone_numbers(self, value: str) -> None:
        for phone_number in self.phone_numbers:
            self.add_phone_number(phone_number)

    def add_phone_number(self, phone_number):
        if is_valid_phone_number(phone_number):
            self._phone_numbers.append(phone_number)
        else:
            raise ValidationError("Номер должен быть в формате +7XXXXXXXXXX")

    def deposit_funds(self, amount: float) -> None:
        self.balance += amount

    def withdraw_funds(self, amount: float) -> None:
        self.balance -= amount

    def transfer_funds(self, amount: float, recipient_id: str, description: str) -> None:
        transfer_funds(self.__dict__, recipient_id, amount, description)



    # @property
    # def currency(self):
    #     return self._currency
    #
    # @currency.setter
    # def currency(self, value: str) -> None:
    #     if value not in self.VALID_CURRENCIES:
    #         raise ValueError(f"Currency must be one of {self.VALID_CURRENCIES}")
    #     self._currency = value


class Transaction:
    _id_counter = 0

    def __init__(
            self,
            from_account: int,
            to_account: int,
            amount: float,
            status: bool,
            id:str = "-1",
            description: str = "",
            created_at: str = ""
    ) -> None:
        self.id = id
        self.from_account = from_account
        self.to_account = to_account
        self.amount = amount
        self.status = status
        self.description = description
        self._created_at = created_at

    @property
    def id(self):
        return self._id

    @id.setter
    def id(self, value: str = "-1") -> None:
        self._id = get_id('data/users.json', value)

    @property
    def created_at(self):
        return self._created_at

    @created_at.setter
    def created_at(self, value: str) -> None:
        if value == "":
            self._created_at = datetime.now().isoformat()
        else:
            self._created_at = value

@dataclass
class ActionInfo:
    """Хранит информацию о действии"""
    text: str
    action: Callable
    args: tuple
    kwargs: dict

class ClickableText:
    def __init__(self):
        self.actions: dict[int, ActionInfo] = {}
        self.next_id = 1

    def add(self, text: str, action: Callable, *args, **kwargs) -> int:
        action_id = self.next_id
        self.actions[action_id] = ActionInfo(text, action, args, kwargs)
        self.next_id += 1
        print(f"[{action_id}] {text}")
        return action_id

    def wait_for_click(self)-> None:
        while True:
            try:
                choice = input("\nВведите номер действия (0 - выход): ")
                if choice == '0':
                    break

                action_id = int(choice)
                if action_id in self.actions:
                    info = self.actions[action_id]
                    info.action(*info.args, **info.kwargs)
                else:
                    print(f"Неверный номер. Доступны: {list(self.actions.keys())}")
            except ValueError:
                print("Пожалуйста, введите число")
            except ValidationError as error:
                print(print(f"{error}"))
            except KeyboardInterrupt:
                break