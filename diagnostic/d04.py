# string = 'Hello! how are you? ...'
# for i in string:
#     print(f" is {i} alphanumeric? -> {i.isalnum()}")
# return "".join(char.lower() for char in text if char.isalnum())

def normalize(string):
    return "".join(char.lower() for char in string if char.isalnum())

def palindrome_checker(string):
    """
    checks if a string is palindrome
    """
    string = normalize(string)

    rev_string = ''
    for i in range(1, len(string) + 1):
        rev_string += string[-i]

    print(rev_string)
    return string == rev_string

word = "A man, a plan, a canal: Panama"

print(normalize(word))
print(palindrome_checker(word))

wd = 'cat'
print(palindrome_checker(wd))

# 9 mins


