def sum_between(arr, a, b):
    sum1 = 0

    for i in range(0, len(arr), 1):
        if arr[i] > a and arr[i] < b:
            sum1 = sum1 + arr[i]

    return sum1



arr = [4, 1, 4, 8, 2, 4, 10, 1]
a = int(input("enter your num: "))
b = int(input("enter your num: "))

result = sum_between(arr, a, b)
print(result)
