def selection_sort(arr, draw):
    steps = 0
    n = len(arr)
    sorted_indices = []

    for i in range(n):
        min_idx = i

        for j in range(i + 1, n):
            steps += 1
            draw(arr, [min_idx, j], sorted_indices, "Selection Sort", steps)

            if arr[j] < arr[min_idx]:
                min_idx = j

        arr[i], arr[min_idx] = arr[min_idx], arr[i]
        sorted_indices.append(i)

    return steps