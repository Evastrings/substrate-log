
def word_count(word, sentence):
    """
    returns the amount of times a word occurs in a sentence
    """
    count = 0
    for word_check in sentence:
        if word_check == word:
            count += 1
    return count

def normalise(worrd):
    """
    removes spaces and punctuations from word
    """
    return "".join(letter.lower() for letter in worrd if letter.isalnum())

def normalize_word_list(list_word):
    """
    returns the normalized words in the list
    """
    result = []
    for w in list_word:
        result.append(normalise(w))
    return result


def word_frquency_counter(sentence):
    """
    returns the top three common words in a sentence
    """
    if not isinstance(sentence, str):
        return "Invalid String"
    

    result = []
    if sentence == "":
        return result

    word_dict = {}
    sentence_list = sentence.split()
    norm_sentence_list = normalize_word_list(sentence_list)

    counted_word = []
    # count = 0
    for word in norm_sentence_list:
        if word not in counted_word:
            word_dict[word] = word_count(word, norm_sentence_list)
            counted_word.append(word)

    sorted_word_list = sorted(word_dict.items(), key=lambda item: item[1])
    for i in range(1, 4):
        result.append(sorted_word_list[-i][0])

    return result




wrrd = "This is the choice of Stein's Gate. It was the smartest of times, it was the dumbest of times OF SMARTESt smARTEST smaRTest, sMaRteST"
c_wrrd = word_frquency_counter(wrrd)

print(c_wrrd)


# #normalizie the workds in wordlist

# print(word_list)

# my_dict = {}

# # my_dict["name"] = "Kurisu"
# # my_dict.append("name": "Kurisu")

# print(my_dict)

# for i in range(1, 5):
#     my_dict[i] = i * -4

# print(my_dict)


# s_test = "it was the dumbest of times, it was the smartest of times"
# s_test_list = s_test.split()
# norm_s_test_list = []
# for w in s_test_list:
#     norm_s_test_list.append(normalise(w))

# gtest = normalize_word_list(s_test_list)

# print(gtest)

# print(f" Is GTEST = NORM STESTLIST: {gtest == norm_s_test_list}")
# print(norm_s_test_list)

# for s in s_test_list:
#     print(f"{s}: -> {word_count(s, s_test_list)}")

# print("================================================================")
# print("================================================================")
# print("================================================================")
# for ssw in norm_s_test_list:
#     print(f"{ssw}: -> {word_count(ssw, norm_s_test_list)}")

# test_dict = {
#     4: "we",
#     6: 3,
#     9: "nnie",
#     8: "eight",
#     1: "one oneo",
#     7: "seven havens",
#     10: "tens of tens",
#     2: 45,
#     5: "half",
#     3: "last but not least"
# }

# # sort_test_dict = sorted(test_dict)
# sort_test_dict = sorted(test_dict.items(), key=lambda item: item[0])

# for i in range(1, 4):
#     print(sort_test_dict[-i][1])


# print(sort_test_dict)
# print(test_dict)

# print("==== FUNCTION TEST =====")

# hg_word = word_frquency_counter(s_test)
# print(hg_word)

# print(word_frquency_counter(""))