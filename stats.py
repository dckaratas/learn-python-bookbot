def get_book_words_count(book_text):
    return len(book_text.split())

def get_book_words_dict(book_text: str) -> dict[str, int]:
    stats = {}
    for s in book_text.lower():
        if not s in stats:
            stats[s] = 1
        else:
            stats[s] += 1
    return stats

def sort_on(word: tuple[str, int])->int:
    return word[1]

def chars_dict_to_sorted_list(stats_dict: dict[str, int]) -> list[tuple[str, int]]:
    new_list = []
    for item in stats_dict:
        new_list.append((item, stats_dict[item]))
    sorted_list =sorted(new_list, reverse=True, key=sort_on)
    return sorted_list
