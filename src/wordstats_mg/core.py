import re
from collections import Counter


def _get_words(text):
    """Split text into a list of lowercase words."""
    return re.findall(r"[a-zA-Z']+", text.lower())


def word_count(text):
    """Return how many words are in the text."""
    return len(_get_words(text))


def reading_time(text, wpm=200):
    """Return estimated reading time in minutes (default 200 words/min)."""
    minutes = word_count(text) / wpm
    return round(minutes, 2)


def most_common_word(text):
    """Return the most frequent word, or None if the text has no words."""
    words = _get_words(text)
    if not words:
        return None
    return Counter(words).most_common(1)[0][0]