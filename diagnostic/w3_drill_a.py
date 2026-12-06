# W3a: group_anagrams(words)

# words must be a list, otherwise raise TypeError("words must be a list").
# Two words are anagrams if their sorted letters are equal.
# Return a list of groups. Each group is a list of words in input order. Groups come in order of first appearance.
# An empty list returns []. A word with no anagram forms its own group. A repeated word stays in its group.

wl = ['listen', 'silent', 'google', 'gogole', 'enlist', 'cat', 'act', 'tac', 'dog']

# [['listen', 'silent', 'enlist'], ['google', 'gogole'], ['cat', 'act', 'tac'], ['dog']]
#RULES
# 1 groups words anagrams
# 2 raises Type error for inputs that are not a list
# 3 returns the group in order of first apearance
print(list('hello').sort())

t = "google"
t_l = list(t)
t_l.sort()
# print(t_l)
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
    checked_words = []
    for word in words:
        for compare_word in words:
            if sort_word(word) not in anagram_dict:
                anagram_dict[sort_word(word)] = []
            else:
                if sort_word(word) == sort_word(compare_word):
                    if word in checked_words:
                        continue
                    anagram_dict[sort_word(word)].append(word)
                    checked_words.append(word)
    print(anagram_dict)
    print(checked_words)
    for value in anagram_dict.values():
        result.append(value)

    return result

print(group_anagrams(wl))

# start 18:39
# stop 18:54