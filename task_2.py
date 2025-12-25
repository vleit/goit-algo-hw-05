def search_with_upper_bound(arr, target):
    """
    Повертає кортеж (кількість ітерацій, верхня межа)
    arr - відсортований список
    target - шукане значення
    """
    low = 0
    high = len(arr) - 1
    iterations = 0
    upper_bound = None

    while low <= high:
        iterations += 1
        mid = (low + high) // 2
        if arr[mid] < target:
            low = mid + 1
        else:
            upper_bound = arr[mid]
            high = mid - 1

    return (iterations, upper_bound)


arr = [1, 3, 5, 7, 9, 11, 13]

print(search_with_upper_bound(arr, 6))  # шукаємо 6
print(search_with_upper_bound(arr, 7))  # шукаємо 7
print(search_with_upper_bound(arr, 0))  # шукаємо 0
print(search_with_upper_bound(arr, 14)) # шукаємо 14
