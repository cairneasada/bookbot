def get_num_words(text):
    words = text.split()
    return len(words)

def character_count(text):
    chars = {}
    for char in text:
        char = char.lower()
        count = chars.get(char, 0)
        chars[char] = count + 1
    return chars

def sort_on(item):
    return item['count']

def sort_char_count(char_count_dict):
    chars = []
    for d in char_count_dict:
        pair = {"char": d, "count": char_count_dict[d]}
        chars.append(pair)

    chars.sort(reverse=True, key=sort_on)
    return chars

