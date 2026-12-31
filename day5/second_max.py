def second_largest(arr):
    first = arr[0]
    second = arr[0]

    for i in range(0, len(arr), 1):
        if arr[i] > first:
            second = first
            first = arr[i]
        elif arr[i] > second and first != arr[i]:
            second = arr[i]

    return second


arr = [10, 50, 20, 40, 90, 40, 60]
result = second_largest(arr)
print(result)
