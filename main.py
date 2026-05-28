
import sys
from pathlib import Path

from stats import count_words, character_count, sorted_character_count


# Simple helper: read the whole book file and return its text as one string.
def get_book_text(file_path):
    # Open file in read mode and return all text.
    with open(file_path, 'r') as file:
        return file.read()


def main():
    # This program expects exactly one command-line argument:
    # the path to a text file (the book to analyze).
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    # Convert the argument to a Path object for easy file checks.
    book_path = Path(sys.argv[1])
    if not book_path.is_file():
        # If file does not exist, print error to stderr and stop.
        print(f"error: file not found: {book_path}", file=sys.stderr)
        sys.exit(1)

    # Read the book text into a single string.
    content_of_the_book = get_book_text(str(book_path))

    # Count words using the helper from stats.py. This returns an int.
    count_of_words = count_words(content_of_the_book)

    # The code below was originally prepared to print a nicer report
    # (title, word count, headers). It is commented out to keep output
    # minimal for simple use. You can uncomment if you want a fuller report.
    # print("============ BOOKBOT ============")
    # print(f"Analyzing book found at {book_path}...")
    # print("----------- Word Count ----------")
    # print(f"Found {count_of_words} total words")
    # print("--------- Character Count -------")

    # Count characters (letters only) and sort them by frequency.
    character_counts = character_count(content_of_the_book)
    sorted_character_counts = sorted_character_count(character_counts)

    # Print every character and its count. Each item is a dict like
    # {"char": "e", "num": 1200} so we show the char and number.
    for item in sorted_character_counts:
        print(f"'{item['char']}: {item['num']}'")

    # print("============= END ================")


main()