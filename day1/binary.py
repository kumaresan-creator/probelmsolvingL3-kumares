def binary(lst, target):
    low = 0
    high = len(lst) - 1
    comparisons = 0

    while low <= high:

        mid = (low + high) // 2

        comparisons = comparisons + 1

        if lst[mid] == target:

            return mid, comparisons

        elif lst[mid] < target:
            
            high = mid - 1
        else:
            low = mid + 1

    return -1, comparisons


# Main code
lst = [76, 64, 56, 49, 43, 32, 28, 17, 7]
target = int(input("enter your num: "))

pos, comp = binary(lst, target)

if pos != -1:
    print("Position", pos)
else:
    print("Element not found")

print("Total comparisons:", comp)
