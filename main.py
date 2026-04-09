import sys
from stats import get_num_words, get_num_char, sort

if len(sys.argv) < 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.ext(1)

def get_book_text(book):
    with open(book) as text:
        file_contents = text.read()
        return file_contents

def main():
    book = sys.argv[1]
    file_contents = get_book_text(book)
    
    num_words = get_num_words(file_contents)
    num_char = get_num_char(file_contents)
    sorted_chars = sort(num_char)
    
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    
    for c in sorted_chars:
        ch = c["char"]
        if not ch.isalpha():
            continue
        print(f"{ch}: {c['num']}")

    print("============= END ===============")


if __name__ == "__main__":
    main()