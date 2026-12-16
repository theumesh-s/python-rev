
import re
from collections import Counter


def read_file(filepath):
    with open(filepath, "r", encoding="utf-8") as file:
        return file.read()


def get_words(text):
    return re.findall(r"\b\w+\b", text.lower())


def count_words(text):
    return len(get_words(text))


def count_characters(text):
    total = len(text)
    without_whitespace = len(
        [char for char in text if not char.isspace()]
    )

    return total, without_whitespace


def count_sentences(text):
    sentences = re.split(r"[.!?]+", text)

    return len([s for s in sentences if s.strip()])


def count_paragraphs(text):
    paragraphs = re.split(r"\n\s*\n", text)

    return len([p for p in paragraphs if p.strip()])


def count_unique_words(text):
    words = get_words(text)

    return len(set(words))


def word_frequency(text, limit=10):
    words = get_words(text)

    return Counter(words).most_common(limit)


def average_sentence_length(text):
    sentences = count_sentences(text)

    if sentences == 0:
        return 0

    return count_words(text) / sentences


def search_word(text, word):
    words = get_words(text)

    return words.count(word.lower())


def generate_report(text):
    total_chars, without_whitespace = count_characters(text)

    report = f"""
========== ANALYSIS REPORT ==========

Total words          : {count_words(text)}
Total characters     : {total_chars}
Without whitespace   : {without_whitespace}
Total sentences      : {count_sentences(text)}
Total paragraphs     : {count_paragraphs(text)}
Unique words         : {count_unique_words(text)}
Avg. sentence length : {average_sentence_length(text):.2f}

========== WORD FREQUENCY ==========

"""

    for word, frequency in word_frequency(text):
        report += f"{word:<20}: {frequency}\n"

    return report


def export_report(report, filepath="report.txt"):
    with open(filepath, "w", encoding="utf-8") as file:
        file.write(report)
