def word_counter(string):
    if not isinstance(string, str):
        return 'Invalid String'

    string = string.lower()
    split_string = string.split()

    counter = 0
    first_c = 0
    second_c = 0
    third_c = 0
    highest_word = ''
    sec_highest_word = ''
    third_highest_word = ''
    result = []

    for word in split_string:
        for word_count in split_string:
            if word == word_count:
                counter += 1

        if counter > first_c:
            third_c = second_c
            third_highest_word = sec_highest_word
            sec_highest_word = highest_word
            highest_word = word
            second_c = first_c
            first_c = counter

    result = [highest_word, sec_highest_word, third_highest_word]

    return result