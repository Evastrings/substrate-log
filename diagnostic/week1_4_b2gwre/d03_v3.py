#start 14:25

# D03 v3 cold (20 min cap, dict counting, top 3 with sorted and a slice, tests on "", "hello world", "!!!", raise TypeError on non-strings).
def normalize_word(word):
    return "".join(char.lower() for char in word if char.isalnum())

def normalize_wordlist(word_list):
    result = []
    for wrd in word_list:
        result.append(normalize_word(wrd))
    return result


def top_words(text):
    """
    returns top 3 words in text
    """
    if not isinstance(text, str):
        raise TypeError("text must be a string")

    count_dict = {}
    split_text = normalize_wordlist(text.split())
    for word in split_text:
        if word == '':
            continue
        if word not in count_dict:
            count_dict[word] = 1
        else:
            count_dict[word] += 1

    sorted_dict = sorted(count_dict.items(), key=lambda item:item[1], reverse=True)

    result = sorted_dict[:3]

    return result


test_1 = "a a a b b c"
test_2 = ""
test_3 = "hello world"
test_4 = "Hello, hello!"
test_5 = "!!!"
test_6 = "hello - world"
test_7 = "x - y - z - x"
test_8 = "!!! ???"



assert top_words(test_1) == [("a",3),("b",2),("c",1)]
assert top_words(test_2) == []
assert top_words(test_3) == [("hello",1),("world",1)]
assert top_words(test_4) == [("hello",2)]
assert top_words(test_5) == []
assert top_words(test_6) == [("hello",1),("world",1)]
assert top_words(test_7) == [("x",2), ("y",1), ("z",1)]
assert top_words(test_8) == []


try:
    top_words(222)
except TypeError as e:
    assert str(e) == "text must be a string", "assertion failed"
else:
    raise AssertionError("top_words function failed to raise TypeError")

print("all pass")
#stop 14:26






# h = ["a", "b", "c"]
# print(h)
# h.pop()
# print(h)
# h.pop(0)
# print(h)
# tt = "wwrd,f"

# , , and "!!! ???"

# print(top_words(test_8))
# # print("" == '')

# test = "Space has a beginning but has no end - infinite, Stars too have a begining but they are by their own power destroyed - finite"
# n_test = test.split()
# print(normalize_wordlist(n_test))
# print(normalize_word(tt))















































# Write top_words(text) using a dict for counting and sorted with a slice for the top 3.
# Ignore case and punctuation. Return up to 3 (word, count) tuples, with ties in first-seen order.
# Raise TypeError on non-string input.
# Test on "a a a b b c", "", "hello world", and "!!!".
# Paste the code as text, with the test output.
# Write start and stop clock times on the paper before you begin.

# print("===DICTIONARY TEST")

# d = {"a":1, "e":5, "i": 9, "o": 15}
# print(d)

# print("a" in d)
# print("u" in d)
# print("u" not in d)


# g = "oh is why is know why oh oh is there is me, is peak" #is, oh, why

# top_g = top_words(g)
# print(top_g)

# for test in [test_1, test_2, test_3, test_4, test_5]:
#     print(f"top 3 words in {test}: is -> {top_words(test)}")


# print(normalize_wordlist(test_5.split()))


# "a a a b b c" gives [("a",3),("b",2),("c",1)]
# "" gives []
# "hello world" gives [("hello",1),("world",1)]
# "!!!" gives []
# "Hello, hello!" gives [("hello",2)]

# def word_counter(word, word_list):
#     count = 0
#     for wrd in word_list:
#         if wrd == word:
#             count += 1
#     return count