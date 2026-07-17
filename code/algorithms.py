def binary_search(sorted_values, target):
    low = 0
    high = len(sorted_values) - 1

    while low <= high:
        middle = (low + high) // 2
        value = sorted_values[middle]
        if value == target:
            return middle
        if value < target:
            low = middle + 1
        else:
            high = middle - 1
    return None


values = [2, 4, 7, 9, 13, 18]
print(binary_search(values, 13))
print(binary_search(values, 8))
