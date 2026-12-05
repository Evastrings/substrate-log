# st = 'This is why this is not good'
# stj = st.split()
# print(stj)
# n = [2,6,7,3,1,0,5,4]
# # print(n.sort())
def my_count(word, string):
    counter = 0
    # splt_str = string.split()
    for i in string:
        if word == i:
            counter += 1

    return counter

def word_counter(string):
    if not isinstance(string, str):
        return 'Invalid String'

    string = string.lower()
    split_string = string.split()

    counter = 0
    first_c = 0
    highest_word = ''
    sec_highest_word = ''
    third_highest_word = ''
    result = []
    counted_words = []

    for word in split_string:
        print(f"highest_word -> {highest_word}")
        print(f"second highest word -> {sec_highest_word}")
        print(f"third highest word -> {third_highest_word}")
        if word not in counted_words:
            counter = my_count(word, split_string)
            if counter > first_c:
                third_highest_word = sec_highest_word
                sec_highest_word = highest_word
                highest_word = word
                first_c = counter
            counted_words.append(word)





            # for word_count in split_string:
            #     if word == word_count:
            #         counter += 1

        # if counter > first_c:
        #     third_c = second_c
        #     third_highest_word = sec_highest_word
        #     sec_highest_word = highest_word
        #     highest_word = word
        #     second_c = first_c
        #     first_c = counter

    result = [highest_word, sec_highest_word, third_highest_word]

    return result


# wrd = 'This is me is is This'

# count_wrd = word_counter(wrd)

# print(count_wrd)

wrd2 = 'FAT ram fat zero two Ram rem ram fat fat zero zero fat zero b is not not fat pet zero anime manga fat zero'

count_wrd2 = word_counter(wrd2)
print(count_wrd2)


# print(my_count('is', wrd))