from datetime import datetime
from storage import load_users, save_users, load_transactions, save_transactions


def add_transaction(username, t_type, amount, note=""):
    transactions = load_transactions(username)

    transactions.append({
        "type": t_type,
        "amount": amount,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "note": note
    })

    save_transactions(username, transactions)


def deposit(username):
    users = load_users()

    try:
        amount = float(input("Сумма: "))
        if amount <= 0:
            print("Ошибка")
            return
    except:
        print("Ошибка")
        return

    users[username]["balance"] += amount
    save_users(users)

    add_transaction(username, "deposit", amount)
    print(f"Баланс: {users[username]['balance']}")


def withdraw(username):
    users = load_users()

    try:
        amount = float(input("Сумма: "))
        if amount <= 0:
            print("Ошибка")
            return
    except:
        print("Ошибка")
        return

    if users[username]["balance"] < amount:
        print("Недостаточно средств")
        return

    users[username]["balance"] -= amount
    save_users(users)

    add_transaction(username, "withdraw", amount)
    print(f"Баланс: {users[username]['balance']}")


def transfer(username):
    users = load_users()

    receiver = input("Получатель: ")

    if receiver not in users:
        print("Пользователь не найден")
        return

    if receiver == username:
        print("Нельзя перевести себе")
        return

    try:
        amount = float(input("Сумма: "))
        if amount <= 0:
            print("Ошибка")
            return
    except:
        print("Ошибка")
        return

    if users[username]["balance"] < amount:
        print("Недостаточно средств")
        return

    users[username]["balance"] -= amount
    users[receiver]["balance"] += amount
    save_users(users)

    add_transaction(username, "transfer_out", amount, f"→ {receiver}")
    add_transaction(receiver, "transfer_in", amount, f"← {username}")

    print(f"Баланс: {users[username]['balance']}")