def show_stats(results, n):
    print("=" * 40)
    print(f"Сравнение алгоритмов (N = {n})")
    print("=" * 40)

    for name, steps in results.items():
        print(f"{name:15} {steps}")

    winner = min(results, key=results.get)

    print("=" * 40)
    print(f"Победитель: {winner}")
    print("=" * 40)