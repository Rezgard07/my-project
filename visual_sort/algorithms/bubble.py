def bubble_sort(arr, draw):
    steps = 0
    n = len(arr)
    sorted_indices = []

    for i in range(n):
        swapped = False
        for j in range(n - i - 1):
            steps += 1
            draw(arr, [j, j + 1], sorted_indices, "Bubble Sort", steps)

            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True

        sorted_indices.append(n - i - 1)

        if not swapped:
            break

    return steps