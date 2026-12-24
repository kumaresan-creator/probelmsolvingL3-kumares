def find_first(words):
    
    first = words[0]

    for i in range(1, len(words)):
        
        if words[i] < first:
            first = words[i]

    return first


words_list = ["kumaresan", "arun", "gowtham", "senthil", "rajesh"]
result = find_first(words_list)

print("First:", result)
