from stats import get_num_words

def get_book_text(book):
    with open(book) as text:
        file_contents = text.read()
        return file_contents

def main():
    book = "books/frankenstein.txt"
    file_contents = get_book_text(book)
    num_words = get_num_words(file_contents)
    print(f"Found {num_words} total words")

if __name__ == "__main__":
    main()