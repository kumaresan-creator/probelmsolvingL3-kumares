# Given an array of integers, count the number of occurrences of the maximum number

def count_vowels(text):
    count = 0
    for i in range(len(text)):
        
        if (text[i] == 'a' or text[i] == 'e' or text[i] == 'i' or text[i] == 'o' or text[i] == 'u' or
            text[i] == 'A' or text[i] == 'E' or text[i] == 'I' or text[i] == 'O' or text[i] == 'U'):
            count = count + 1
    return count

text = input("Enter a string: ")
print("Total vowels:", count_vowels(text))
