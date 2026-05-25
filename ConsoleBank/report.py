from storage import load_users, load_transactions


def show_report(username):
    users = load_users()
    transactions = load_transactions(username)

    print("=" * 55)
    print(f"Пользователь: {username}")
    print(f"Баланс: {users[username]['balance']:.2f} ₸")
    print("=" * 55)

    print(f"{'Дата':20} {'Тип':15} {'Сумма':10} {'Примечание'}")
    print("-" * 55)

    for t in transactions[-10:]:
        print(
            f"{t['date']:20} {t['type']:15} {t['amount']:10.2f} {t['note']}"
        )

    print("=" * 55)