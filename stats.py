from typing import TypedDict


# A small TypedDict to describe the shape of the character count results.
class CharacterCount(TypedDict):
    char: str
    num: int


def count_words(text_from_book: str) -> int:
    """Count words in the given text.

    Simple method: split text by whitespace and return number of parts.
    This is not perfect for all languages, but it is fine for plain English
    text for learning and simple analysis.
    """
    words = text_from_book.split()
    return len(words)


def character_count(text_from_book: str) -> dict:
    """Return a dictionary mapping each letter to its frequency.

    - Convert text to lowercase so 'A' and 'a' are the same.
    - Only count alphabetic characters (ignore numbers, punctuation, spaces).
    - The result is a dict like {'a': 120, 'b': 35}
    """
    lower_text = text_from_book.lower()
    character_counts: dict[str, int] = {}
    for char in lower_text:
        # Skip any character that is not a letter.
        if not char.isalpha():
            continue
        # Increase count for this character (start from 0 if new).
        character_counts[char] = character_counts.get(char, 0) + 1
    return character_counts


def sorted_character_count(character_counts: dict) -> list[CharacterCount]:
    """Convert the character count dict into a sorted list.

    The function returns a list of TypedDicts, each with keys `char` and
    `num`. The list is sorted from the most frequent letter to the least.
    Example output: [{'char': 'e', 'num': 1200}, {'char': 't', 'num': 900}]
    """
    sorted_list = sorted(character_counts.items(), key=lambda x: x[1], reverse=True)
    return [{"char": c, "num": n} for c, n in sorted_list]