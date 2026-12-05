"""is_prime and anagrams"""

def is_prime(n):
    if not isinstance(n, int):
        return 'Invalid Integer'
    if n > 1:
        for factor in range(2, int(n ** 0.5) + 1):
            if n % factor == 0:
                return False
        return True
    else:
        return False

for i in range(1, 101):
    if is_prime(i):
        print(i)

#14 mins

#Given a group of words, group the anagrams together

def group_anagrams(lst):
    """
    groups anagrams together
    """

    anagram_checklist = []
    result = []
    for word in lst:
        if sorted(word) not in anagram_checklist:
            for word_compare in lst:
                if sorted(word) == sorted(word_compare):
                    result.append(word_compare)
        anagram_checklist.append(sorted(word))

    return result

llst = ["listen", "google", "enlist", "gogole", "silent"]

anglist = group_anagrams(llst)

print(anglist)

nm = ['act', 'box', 'cat', 'tac', 'mean', 'kousuke', 'name', 'oxb', 'mane', 'hbo', 'neam', 'amen', 'civic']

print(group_anagrams(nm))

# f = 'enlist'
# print(f)

# g = 'listen'
# print(g)



# print(sorted(f))

# ff = "".join(sorted(f))

# print(ff)

# print(sorted(f) == sorted(g))