def cart(arr):

    sum1 = 0

    for i in range (0,len(arr),1):
        if arr[i][0] == "M" :
            qty=int(arr[i][2]) * 500

        elif arr[i][0] == "J" :
            qty = int(arr[i][2]) * 3000 
        
        elif arr[i][0] == "T" :
            qty = int(arr[i][2]) * 1500
        
        elif arr[i][0] == "P" :
            qty =  int(arr[i][2]) * 10

        else:
            print("Invalid item:", arr[i][0])
            qty = 0 

        sum1 = sum1 + qty 

    return sum1


arr=["M 3","J 1","T 2","P 3"]
result = cart(arr)
print(result,"INR")