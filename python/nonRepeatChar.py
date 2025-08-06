#Given a string, find the first character that does not repeat anywhere in the string. Return None if all characters repeat.
#Input: "Hello"
#Output: "H"
#Input: "Swiss"
#Output: "w"

def find_unique_char(text): 
    char_count = {}

    for letter in text:
        if letter in char_count:
            char_count[letter] += 1
        else:
            char_count[letter] = 1

    for letter in text:
        if char_count[letter] == 1:
            return letter

    return None  
    print(find_unique_char("Hello"))  
    print(find_unique_char("Swiss"))  
    