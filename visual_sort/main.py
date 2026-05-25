import random
import matplotlib.pyplot as plt

from visualizer import draw
from stats import show_stats
from algorithms.bubble import bubble_sort
from algorithms.selection import selection_sort
from algorithms.insertion import insertion_sort


while True:
    try:
        n = int(input("Количество элементов (5-50): "))
        if 2 <= n <= 100:
            break
    except:
        print("Ошибка")

array = [random.randint(1, 100) for _ in range(n)]

print("1 - Bubble")
print("2 - Selection")
print("3 - Insertion")
print("4 - Все")

choice = input("Выбор: ")

results = {}

if choice == "1":
    arr = array.copy()
    plt.figure()
    results["Bubble"] = bubble_sort(arr, draw)

elif choice == "2":
    arr = array.copy()
    plt.figure()
    results["Selection"] = selection_sort(arr, draw)

elif choice == "3":
    arr = array.copy()
    plt.figure()
    results["Insertion"] = insertion_sort(arr, draw)

elif choice == "4":
    arr = array.copy()
    plt.figure()
    results["Bubble"] = bubble_sort(arr, draw)

    arr = array.copy()
    plt.figure()
    results["Selection"] = selection_sort(arr, draw)

    arr = array.copy()
    plt.figure()
    results["Insertion"] = insertion_sort(arr, draw)

show_stats(results, n)
plt.show()