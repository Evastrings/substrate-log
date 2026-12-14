#challenge questions

# Challenge 1 — Strings

# What is the difference between:
# name = "Lucky Cyan"

# and:
# name = " Lucky Cyan "

# Which string operation would you use to remove the unnecessary spaces?

# Ans: The difference between themis the whitespace before and after the string in the second variable. the first has a length of 10,
#while the second has a length of 12
# the string operation that would remove the whitespace is the .strip() method

# Challenge 2 — Input

# Why does this code produce an error when the user enters "eighty"?
# energy = int(input("Energy: "))

# because eighty can't be converted into an integer
# What Python exception would you expect?
# it raises ValueError

# Challenge 3 — File handling

# Explain the difference between "w" and "a" when opening a file.
# 'w' means writing mode, it creates the file if it doesn't exists and writes to the file, it overwrites existing content if the file does exist
# while 'a' means append mode, it raises a FileNotFoundError if the file doesn't exists, and then writes the content to the end of the file
# usually where the cursor/seek it

# What could go wrong if you accidentally use "w" when you intended to append?
# accidentally using 'w' instead of 'a' would result in lose of the file because 'w' would overwrite the existing content 

# Challenge 4 — JSON

# Explain the difference between:
# json.dump()
# and:
# json.load()
# What does each function return or accomplish?
# json.dump() is used for converting python dictionary to json format[serialization] while json.load is used for converting json to python dictionary[deserialization]

# Challenge 5 — Engineering design

# Imagine your anime world contains 10,000 characters.
# Would you prefer to put all file-handling code inside main.py, or create a separate persistence.py module?
# Explain your decision using the concept of separation of concerns.
# I'd prefer to create a separate persistence module because it's easier to maintain, allowing main.py to do lots of things makes code
# difficult to debug, so creating a separate module with an assigned task ensures a module does one thing ehich makes code easier to debug

# A few refinements
# Challenge 1: Exactly right. Your length calculations are correct: "Lucky Cyan" has 10 characters, while " Lucky Cyan " has 12, including the two spaces.

# Challenge 2: Exactly right. "eighty" cannot be interpreted as an integer by int(), so Python raises ValueError.

# Challenge 3: Almost entirely right. Your description of "w" is correct. The nuance is that "a" generally creates the file if it doesn't exist; it does not normally raise FileNotFoundError just because the file is missing. Append mode writes at the end of the file.

# Challenge 4: Correct. One additional detail: json.dump() writes JSON data to a file-like object and returns None; json.load() reads JSON data from a file-like object and returns the corresponding Python object. That object could be a dictionary, list, string, number, Boolean, or None—not necessarily a dictionary.

# Challenge 5: Strong answer. You correctly connected persistence.py to separation of concerns. As the project grows, this lets the main program focus on application flow while the persistence module handles saving and loading. That's a design habit used in real software engineering.
