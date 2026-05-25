from auth import register, login
from account import deposit, withdraw, transfer
from report import show_report


def account_menu(username):
    while True:
        print(f"\n=== Меню аккаунта [{username}] ===")
        print("1. Пополнить счёт")
        print("2. Снять средства")
        print("3. Перевести")
        print("4. Отчёт")
        print("0. Выйти")

        choice = input("Выбор: ")

        if choice == "1":
            deposit(username)
        elif choice == "2":
            withdraw(username)
        elif choice == "3":
            transfer(username)
        elif choice == "4":
            show_report(username)
        elif choice == "0":
            break
        else:
            print("Ошибка")


def main():
    while True:
        print("\n=== Консольный банк ===")
        print("1. Войти")
        print("2. Зарегистрироваться")
        print("0. Выход")

        choice = input("Выбор: ")

        if choice == "1":
            user = login()
            if user:
                account_menu(user)
        elif choice == "2":
            register()
        elif choice == "0":
            break
        else:
            print("Ошибка")


main()