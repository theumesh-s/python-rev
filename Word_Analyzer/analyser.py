
import re
from collections import Counter


def read_file(filepath):
    '''
    - filepath — Location of the file.
    - "r" — Opens the file in read mode.
    - encoding="utf-8" — Supports Unicode characters.
    - file.read() — Reads the entire file.
    - with — Automatically closes the file after reading.
    '''
    with open(filepath, "r", encoding="utf-8") as file:
        return file.read()


def get_words(text):
    r"""
    re.findall()	Returns all matching patterns
    text.lower()	Converts text to lowercase
    r prefix tells Python to treat backslashes as literal characters rather than escape sequences.

    \w — Word character - Matches a single letter, digit or underscore.  
    ['H', 'i', '1', '2', '3']
    It does not match spaces or punctuation.

    + — One or more - Adding + after \w matches one or more consecutive word characters. ['Hi', '123']

    re.findall() returns a list of all non-overlapping matches of the given pattern in the string.
    eg - for cat - cat cat-egory wild-cat i.e. 3 cats. Output = ['cat', 'cat', 'cat']
    But with \b wordboundary - To match only the complete word
    A word boundary is a position between a word character and a non-word character, or at the beginning or end of a string next to a word character.
    re.findall(r"\bcat\b", "cat category wildcat") --- ['cat']
    """
    return re.findall(r"\b\w+\b", text.lower())


def count_words(text):
    """get_words() converts the text into a list of words. Then, len() counts its elements."""
    return len(get_words(text))


def count_characters(text):
    """char.isspace() checks whether a character is whitespace, including spaces, tabs and newlines."""
    total = len(text)
    without_whitespace = len(
        [char for char in text if not char.isspace()]
    )

    return total, without_whitespace


def count_sentences(text):
    '''
    re.split() splits the text whenever it encounters ., ! or ?.
    ['Hello world', ' How are you', ' I am fine', '']
    return statement - This line counts the number of non-empty sentences using a list comprehension.
    s.strip() - Removes leading and trailing whitespace from a string.
    if s.strip() - Checks whether the string contains anything other than whitespace. Python treats empty strings as False and non-empty strings as True.
    As for first 3 its true, so we count 3.
    '''
    sentences = re.split(r"[.!?]+", text)

    return len([s for s in sentences if s.strip()])


def count_paragraphs(text):
    r'''
    Expression	Meaning
    \n	        Newline
    \s	        Whitespace character
    *	        Zero or more occurrences
    \n\s*\n	    Two newlines with optional whitespace between them
    '''
    paragraphs = re.split(r"\n\s*\n", text)

    return len([p for p in paragraphs if p.strip()])


def count_unique_words(text):
    """A Python set cannot contain duplicate elements."""
    words = get_words(text)

    return len(set(words))


def word_frequency(text, limit=10):
    '''
    Counter is a built-in Python standard library class that counts occurrences of elements.
    words = ['python', 'is', 'python', 'easy']
    print(Counter(words)) == Counter({'python': 2, 'is': 1, 'easy': 1})
    The most_common(limit) method returns the most frequent elements in descending frequency order.

    limit specifies the maximum number of most frequently occurring words to return. i.e. Top 10 or top 5
    limit=10 is a default parameter. If you don't provide a value for limit, Python automatically uses 10.

    most_common(limit) method returns the most frequent elements in descending frequency order.
    '''
    words = get_words(text)

    return Counter(words).most_common(limit)


def average_sentence_length(text):
    sentences = count_sentences(text)

    if sentences == 0:
        return 0

    return count_words(text) / sentences


def search_word(text, word):
    """Converting the search word to lowercase makes the search case-insensitive."""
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
    """w - write files"""
    with open(filepath, "w", encoding="utf-8") as file:
        file.write(report)
