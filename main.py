from auth import registration, login
from models import ClickableText

# def main():
#
# if __name__ == "__main__":
#     main()


# Использование
menu = ClickableText()
menu.add("Регистрация", registration)
menu.add("Войти", login)

menu.wait_for_click()