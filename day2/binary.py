def binary(arr, target):
    low = 0
    high = len(arr) - 1
    comparisons = 0
    position = -1  

    while low <= high:
        mid = (low + high) // 2
        comparisons = comparisons + 1

        if arr[mid] == target:
            position = mid
            break

        elif arr[mid] > target:
            high = mid - 1  

        else:
            low = mid + 1  


    return position, comparisons


arr = [10, 20, 30, 40, 50, 60, 70]
target = int(input("Enter your num: "))

position, comparisons = binary(arr, target)

if position != -1:
    print(position)
else:
    print("Element not found")

print(comparisons)
