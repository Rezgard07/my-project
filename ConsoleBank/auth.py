import hashlib
from storage import load_users, save_users


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


def register():
    users = load_users()

    login = input("Логин: ")
    password = input("Пароль: ")

    if login in users:
        print("Логин занят")
        return

    if not login.isalnum() or len(login) < 3:
        print("Некорректный логин")
        return

    if len(password) < 6:
        print("Пароль слишком короткий")
        return

    users[login] = {
        "password_hash": hash_password(password),
        "balance": 0.0,
        "blocked": False,
        "failed_attempts": 0
    }

    save_users(users)
    print("Регистрация успешна")


def login():
    users = load_users()

    username = input("Логин: ")
    password = input("Пароль: ")

    if username not in users:
        print("Пользователь не найден")
        return None

    user = users[username]

    if user["blocked"]:
        print("Аккаунт заблокирован")
        return None

    if user["password_hash"] == hash_password(password):
        user["failed_attempts"] = 0
        save_users(users)
        print("Вход выполнен")
        return username

    user["failed_attempts"] += 1

    if user["failed_attempts"] >= 3:
        user["blocked"] = True
        print("Аккаунт заблокирован")
    else:
        print(f"Неверный пароль. Осталось {3 - user['failed_attempts']} попытки")

    save_users(users)
    return None