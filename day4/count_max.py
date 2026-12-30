def count_max(num):


    max1 = num[0]
    count = 0

    if len(num) == 0 :
        return 0

    else:
        for i in range (0,len(num),1):
            if num[i] > max1 :
                max1 = num[i]
                count = 1
            elif num [i] == max1 :
                count = count + 1

        return count

num = [4, 8, 2, 8, 5, 8, 1]

result = count_max(num)

print("The maximum number occurs", result , "time in this array")

            
