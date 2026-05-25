def insertion_sort(arr, draw):
    steps = 0

    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > key:
            steps += 1
            draw(arr, [j, j + 1], list(range(i)), "Insertion Sort", steps)

            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key

    return steps