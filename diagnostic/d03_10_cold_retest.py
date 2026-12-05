# Block 1b: D03 10-day cold re-test (20 min cap, straight after, no waiting for grading)
# Rewrite top_words closed-book. Write your rules first, including your tie rule, 
# and work the hand values before any assert. Required: a TypeError test with an else branch, the !!! case, 
# and one odd case of your own. Use this text for the main test, which includes a standalone !!! token:

#  The cat sat; and THE bat!!! sat sat !!!

# start 15:45
# RULES:
#1 returns the top words in lower case
#2 incase of a tie, returns the word that comes first in the original order
#3 doesn't counts accepts non alphanumeric characters
#4 returns [] for non alphanumeric letters
#5 skips empty string
#6 returns top 3 words in a sentence
#6 raise type error for invalid strings
#7

t1 = "The cat and the hat." #[('the', 2), ('cat', 1), ('and', 1)]
t2 = "The cat sat" #[('the', 1), ('cat', 1), ('sat', 1)]
t3 = "THE bat!!! sat sat !!!" #[('sat', 2), ('the', 1), ('bat', 1)]
t4 = "The cat and the hat. The cat sat; and THE bat!!! sat sat !!!" # [('the', 4), ('sat', 3), ('cat', 2)]
t5 = "!!!" #[]
t6 = "?? can you see? the mark?? ??" #[('can', 1), ('you', 1), ('see', 1)]

def normalise_word(word):
    return "".join(char.lower() for char in word if char.isalnum())


def normalise_list(word_list):
    return [normalise_word(w) for w in word_list]

def top_words(sentence):
    top_words_dict = {}
    if not isinstance(sentence, str):
        raise TypeError("Sentence must be string")
    sentence_list = sentence.split()
    normalise_sentence = normalise_list(sentence_list)

    for counted_word in normalise_sentence:
        if counted_word == '':
            continue
        if counted_word in top_words_dict:
            top_words_dict[counted_word] += 1
        else:
            top_words_dict[counted_word] = 1
    sorted_words = sorted(top_words_dict.items(), key=lambda item: item[1], reverse=True)

    return sorted_words[:3]

assert top_words(t1) == [('the', 2), ('cat', 1), ('and', 1)], "top_words failed on t1"
assert top_words(t2) == [('the', 1), ('cat', 1), ('sat', 1)], "top_words failed on t2"
assert top_words(t3) == [('sat', 2), ('the', 1), ('bat', 1)], "top_words failed on t3"
assert top_words(t4) == [('the', 4), ('sat', 3), ('cat', 2)], "top_words failed on t4"
assert top_words(t5) == [], "top_words failed on t5"
assert top_words(t6) == [('can', 1), ('you', 1), ('see', 1)], "top_words failed on t6"

try:
    top_words(100000)
except TypeError as e:
    assert str(e) == "Sentence must be string"
else:
    raise AssertionError("top_words failed to raise TypeError for 100000")

print("ALL TEST PASS")

# stop 16:05

















# tests = [t1, t2, t3, t4, t5, t6]
# for test in tests:
#     print(f" test{test}: -> {top_words(test)}")