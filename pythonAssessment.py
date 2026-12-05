import re
from collections import Counter


def count_specific_word(text, search_word):
    if not text or not search_word:
        return 0

    words = re.findall(r"[a-z0-9]+", text.lower())
    target = search_word.lower().strip()
    count = 0

    for word in words:
        if word == target:
            count += 1
        else:
            continue

    return count

def identify_most_common_word(text):
    words = re.findall(r"[a-z0-9]+", text.lower())
    return Counter(words).most_common(1)[0][0] if words else None

def calculate_average_word_length(text):
    if not text or not text.strip():
        return 0
    else:
        words = re.findall(r"[A-Za-z0-9]+", text)
        if not words:
            return 0

        total_chars = 0
        index = 0
        while index < len(words):
            total_chars += len(words[index])
            index += 1

        return total_chars / len(words)


def count_paragraphs(text):
    if not text or not text.strip():
        return 1
    paragraphs = [p for p in re.split(r"\r?\n\s*\r?\n", text.strip()) if p.strip()]
    return len(paragraphs)

def count_sentences(text):
    if not text or not text.strip():
        return 1
    sentences = [s for s in re.split(r"[.!?]+", text.strip()) if s.strip()]
    return len(sentences)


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
    print(f"Number of paragraphs: {count_paragraphs(article_text)}")
    print(f"Number of sentences: {count_sentences(article_text)}")