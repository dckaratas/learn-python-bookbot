import sys
from stats import get_book_words_dict, get_book_words_count, chars_dict_to_sorted_list

# curl -L "https://storage.googleapis.com/qvault-webapp-dynamic-assets/course_assets/mobydick.txt" -o books/mobydick.txt
# curl -L "https://storage.googleapis.com/qvault-webapp-dynamic-assets/course_assets/prideandprejudice.txt" -o books/prideandprejudice.txt

def get_book_text(path):
    with open(path) as f:
        return f.read()

def print_report(book_path: str, word_count: int, sorted_list: list[tuple[str, int]]):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {word_count} total words")
    print("--------- Character Count -------")
    for item in sorted_list:
        if item[0].isalpha():
            print(f"{item[0]}: {item[1]}")
    print("============= END ===============")

def main():
    #frankenstein_book_path = "books/frankenstein.txt"
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    else:
        book_path = sys.argv[1]
        book_text = get_book_text(book_path)
        book_word_count = get_book_words_count(book_text)
        book_word_stats = get_book_words_dict(book_text)
        sorted_dict_list = chars_dict_to_sorted_list(book_word_stats) 
        print_report(book_path, book_word_count, sorted_dict_list)

main()