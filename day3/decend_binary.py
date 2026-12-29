def descend_binary(arr, target):
    low = 0
    high = len(arr) - 1
    comparisons = 0
    position = 0

    while low <= high:
        mid = (low + high) // 2
        

        if arr[mid] == target:
            position = mid 
            comparisons = comparisons + 1
            break

        elif arr[mid] > target:
            low = mid + 1            
            comparisons = comparisons +1 
        else:
            high = mid - 1          
            comparisons = comparisons + 1


    if low > high :
        position = -1

    return position , comparisons  


arr = [70, 60, 50, 45, 40, 35, 30, 20, 10, 5]
target = int(input("Enter your num: "))

result =descend_binary(arr, target)

print(result)



