
def get_num_words(text):
    words = text.split()
    return len(words)

def get_num_characters(text):
    characters = {}

    for letter in text:
        if letter.lower() in characters:
            characters[letter.lower()] += 1
        else:
            characters[letter.lower()] = 1
    return characters


def get_num(e):
    for d in e:
        if d == "num":
            return e[d] 

def sort_results(count_char):
    list_of_counted_characters = []

    for key in count_char:
        each_caracter = {"char": None, "num": None}
        each_caracter["char"] = key
        each_caracter["num"] = count_char[key]
        list_of_counted_characters.append(each_caracter)

    list_of_counted_characters.sort(key=get_num, reverse=True)
    return list_of_counted_characters