import re
import hashlib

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