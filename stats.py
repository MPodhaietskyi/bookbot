import sys

def get_num_words(text):
    list_of_words = text.split()
    return str(len(list_of_words))

def get_num_letters(text):
    list_of_letters = list(text)
    dictionary = {}
    for char in list_of_letters:
        char_l = char.lower()
        if char_l.isalpha():
            if char_l not in dictionary:
                dictionary[char_l] = 1
            else:
                dictionary[char_l] = dictionary[char_l] + 1
    return dictionary
        
def sorted_list(dictionary):
    new_list = []
    for char in dictionary:
        new_list.append({"char": char, "num": dictionary[char]})
    new_list.sort(reverse=True, key=sort_on)
    return new_list

def sort_on(items):
    return items["num"]

def get_path():
    if len(sys.argv) == 1:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    elif len(sys.argv) == 2:
        return sys.argv[1]