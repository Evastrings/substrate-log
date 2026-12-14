# W3a: group_anagrams(words)

# words must be a list, otherwise raise TypeError("words must be a list").
# Two words are anagrams if their sorted letters are equal.
# Return a list of groups. Each group is a list of words in input order. Groups come in order of first appearance.
# An empty list returns []. A word with no anagram forms its own group. A repeated word stays in its group.

wl = ['listen', 'silent', 'google', 'gogole', 'enlist', 'cat', 'act', 'tac', 'dog']
wl2 = ['aa', 'aa', 'b']

# [['listen', 'silent', 'enlist'], ['google', 'gogole'], ['cat', 'act', 'tac'], ['dog']]
#RULES
# 1. words must be a list, otherwise raise TypeError("words must be a list").
# 2. Two words are anagrams if their sorted letters are equal.
# 3. Return a list of groups. Each group is a list of words in input order. Groups come in order of first appearance.
# 4. An empty list returns []. A word with no anagram forms its own group. A repeated word stays in its group.

def sort_word(word):
    word_letters = list(word)
    word_letters.sort()
    result = "".join(ch for ch in word_letters)
    return result


def group_anagrams(words):
    if not isinstance(words, list):
        raise TypeError("words must be a list")
    result = []
    anagram_dict = {}
    for word in words:
        sorted_word = sort_word(word)
        if sorted_word not in anagram_dict:
            anagram_dict[sorted_word] = [word]
        else:
            anagram_dict[sorted_word].append(word)

    for value in anagram_dict.values():
        result.append(value)


    return result


assert group_anagrams(wl) == [['listen', 'silent', 'enlist'], ['google', 'gogole'], ['cat', 'act', 'tac'], ['dog']], "group_anagrams failed for wl"
assert group_anagrams(wl2) == [['aa', 'aa'], ['b']], "group_anagram(w12) failed to give [['aa', 'aa'], ['b']]"
assert group_anagrams([]) == [], "group_anagram func failed to give [] fir empty list"

try:
    group_anagrams("words")
except TypeError as e:
    assert str(e) == "words must be a list"
else:
    raise AssertionError("group anagrams failed to raise TypeError for string")

print("ALL TEST PASS")
# start 19:30
# stop 19:40
















# for word in words:
    #     if sort_word(word) not in anagram_dict:
    #         anagram_dict[sort_word(word)] = []
    #     else:
    #         anagram_dict[sort_word(word)].append([w for w in words if sort_word(word) == sort_word(w)])
    # print(anagram_dict)
    # for value in anagram_dict.values():
    #         result.append(value)