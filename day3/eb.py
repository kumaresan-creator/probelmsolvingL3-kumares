def eb_bill (arr) :
    total = 0
    for i in range (0,len(arr),1):
        if arr[i] <= 100 and arr[i] > 0 :
            bill = arr[i] * 8 

        elif arr[i] > 100 and arr[i] <= 300 :
            a = arr[i] - 100 
            bill = (a * 12) + 800 

        elif arr[i] > 300 :

            b = arr[i] - 300 

            bill = (b * 15) + 3200


        total = total + bill 

    return total 

arr = [350, 150, 100]
result = eb_bill(arr)
print("Total Bill Amount:", result)

        
