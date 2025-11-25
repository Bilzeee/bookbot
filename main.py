from stats import get_num_words, get_num_characters, sort_results
import sys


def main():
    program_ussage_info()
    book_path = sys.argv[1]
    text = get_book_text(book_path)
    num_words = get_num_words(text)
    num_characters = get_num_characters(text)
    sorted_list = sort_results(num_characters)
    print_clean_report(book_path, num_words, sorted_list)

def get_book_text(path):
    with open (path) as f:
        file_contents = f.read()
    return file_contents

def print_clean_report(book_path, num_words, data):
    print("============ BOOKBOT ============")
    print(f"Analyzying book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for element in data:
        if element["char"].isalpha():
            print(f"{element['char']}: {element['num']}")

    print("============= END ===============")

def program_ussage_info():
    if len(sys.argv) <= 1:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)


main()




