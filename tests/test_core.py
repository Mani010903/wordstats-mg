from wordstats_mg import word_count, reading_time, most_common_word


def test_word_count_basic():
    assert word_count("hello big world") == 3


def test_word_count_ignores_punctuation_and_case():
    assert word_count("Hello, HELLO! hello.") == 3


def test_word_count_empty():
    assert word_count("") == 0


def test_reading_time():
    assert reading_time("word " * 200) == 1.0


def test_reading_time_custom_wpm():
    assert reading_time("word " * 300, wpm=300) == 1.0


def test_most_common_word():
    assert most_common_word("the cat and the hat") == "the"


def test_most_common_word_empty():
    assert most_common_word("") is None