import re
from collections import Counter


def count_specific_word(text, search_word):
    if not text or not search_word:
        return 0
    words = re.findall(r"[a-z0-9]+", text.lower())
    target = search_word.lower().strip()
    return words.count(target)


def identify_most_common_word(text):
    words = re.findall(r"[a-z0-9]+", text.lower())
    return Counter(words).most_common(1)[0][0] if words else None

def calculate_average_word_length(text):
    if not text:
        return 0
    words = re.findall(r"[A-Za-z0-9]+", text)
    if not words:
        return 0
    total_chars = sum(len(word) for word in words)
    return total_chars / len(words)


if __name__ == "__main__":
    with open("News Article for Python Assessment.txt", "r", encoding="utf-8") as file:
        article_text = file.read()

    target_word = "pie"
    word_count = count_specific_word(article_text, target_word)
    common_word = identify_most_common_word(article_text)
    avg_length = calculate_average_word_length(article_text)
    print(f"Occurrences of '{target_word}': {word_count}")
    print(f"Most common word: '{common_word}'")
    print(f"Average word length: {avg_length:.2f}")
