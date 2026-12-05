# D03: Word frequency. Write a function top_words(text, n=3) that returns the n most frequent words as a list of (word, count) pairs, highest count first.

# Rules:

# Ignore case and punctuation. "Go," and "GO!" are the same word.
# If the text has fewer than n distinct words, return what there is. If it has none, return an empty list.
# If text is not a string, raise a TypeError with a message.
# Write the expected values by hand before you run anything.

# Tests: write at least three asserts, with these two included:

# top_words("Go, go, GO! stop. Stop? wait") should give [("go", 3), ("stop", 2), ("wait", 1)].
# top_words("!!!") should give [].

# The third test is yours, and it should be an odd case. Add one test that checks the TypeError is raised, using the try/except/else pattern you used on B2.

# start 19:16
def normalize_word(word):
    return "".join(char.lower() for char in word if char.isalnum())

def normalize_word_list(word_list):
    result = []
    for word in word_list:
        result.append(normalize_word(word))
    return result



def top_words(text, n = 3):
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    text_split = text.split()
    text_list = normalize_word_list(text_split)

    counted_dict = {}
    for counted_word in text_list:
        if counted_word == '':
            continue 
        if counted_word not in counted_dict:
            counted_dict[counted_word] = 1
        else:
            counted_dict[counted_word] += 1
    sorted_dict = sorted(counted_dict.items(), key=lambda item: item[1], reverse=True)

    result = sorted_dict[:n]

    return result



print(top_words("Go, go, GO! stop. Stop? wait", 4))

assert top_words("Go, go, GO! stop. Stop? wait") == [("go", 3), ("stop", 2), ("wait", 1)], "assertion failed"
assert top_words("Go, go, GO! stop. Stop? wait", 2) == [('go', 3), ('stop', 2)], "assertion when n=2 failed"
assert top_words("!!!") == [], "assertion for !!! failed"
assert top_words("## &&&", 4) == [], "assertion failed for ## &&&"
try:
    top_words(123)
except TypeError as e:
    assert str(e) == "text must be a string"
else:
    raise AssertionError("top_words function did not raise TypeError")

print("ALL TEST PASS")
# Stop: 19:11


# test_dict = {
#     'a':5,
#     'b':4,
#     'c':3,
#     'd':7
# }

# test_s = sorted(test_dict.items(), key=lambda item: item[1], reverse=True)

# print(test_s)