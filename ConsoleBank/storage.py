import json
import os

USERS_FILE = "users.json"


def load_users():
    if not os.path.exists(USERS_FILE):
        with open(USERS_FILE, "w", encoding="utf-8") as f:
            json.dump({}, f)

    with open(USERS_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_users(users):
    with open(USERS_FILE, "w", encoding="utf-8") as f:
        json.dump(users, f, indent=4)


def load_transactions(username):
    path = f"transactions/{username}.json"

    if not os.path.exists("transactions"):
        os.makedirs("transactions")

    if not os.path.exists(path):
        with open(path, "w", encoding="utf-8") as f:
            json.dump([], f)

    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def save_transactions(username, transactions):
    path = f"transactions/{username}.json"

    with open(path, "w", encoding="utf-8") as f:
        json.dump(transactions, f, indent=4)