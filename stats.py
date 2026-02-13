def word_count(text):
    return len(text.split())

def char_count(text):
    char_dict = {}
    lower_case_word = text.lower()
    split_word = lower_case_word.split() #split into words
    
    for word in split_word: 
        for w in word: #split into characters
            w. split()
            if w not in char_dict:
                char_dict[w] = 1
                continue
            char_dict[w] += 1
        
    return char_dict

def sort_on(items): #comparator
    return items["num"]

def sort(dictionary):
    list_dictionary = []
    
    for i in dictionary:
        sub_dict = {}
        sub_dict["char"] = i
        sub_dict["num"] = dictionary[i]
        list_dictionary.append(sub_dict)
        
    list_dictionary.sort(reverse=True, key=sort_on)
    
    return list_dictionary
