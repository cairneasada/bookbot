from stats import character_count, get_num_words, sort_char_count  

import sys


def get_book_text(filepath):
    with open(filepath) as file:
        return file.read()
    
def main():
    if len(sys.argv) != 2:
        print('Usage: python3 main.py <path_to_book>')
        sys.exit(1) 

    book = sys.argv[1]
    # Read the book
    book_text = get_book_text(book)

    # Get stats
    wc = get_num_words(book_text)
    chars = character_count(book_text)
    sorted_chars = sort_char_count(chars)

    # Print out the stats
    print('============ BOOKBOT ============')
    print(f'Analyzing book found at {book}...')

    print('----------- Word Count ----------')
    print(f'Found {wc} total words')

    print('--------- Character Count -------')

    for d in sorted_chars:
        char = d.get('char')
        if char.isalpha():
            count = d.get('count')
            print(f'{char}: {count}')

main()