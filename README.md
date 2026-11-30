# wordstats-mg

A tiny library to analyse text.

## Usage

    from wordstats_mg import word_count, reading_time, most_common_word

    text = "the cat and the hat"
    print(word_count(text))        # 5
    print(reading_time(text))      # 0.03
    print(most_common_word(text))  # the