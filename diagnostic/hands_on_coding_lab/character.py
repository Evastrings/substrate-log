# Project 1: Anime Character State Engine — Version 0.1
# Your mission
# Create a Python program that stores a character and simulates a basic training session.

cyan = {
    'name': 'Lucky Cyan',
    'age': 21,
    'energy': 70,
    'abilities': ['Trust', 'Good luck', 'Luck imbuing', 'Energy arrows'],
    'level': 7,
    'location': 'X City'
}

print(cyan)

def train_character(character):
    character['energy'] += 10
    print(f"{character['name']}'s energy increased by 10")
    if character['energy'] >= 100:
        character['level'] += 1
        character['energy'] -= 100


train_character(cyan)

print("=== AFTER FIRST TRAINING AT DOS ===")
print(cyan)

train_character(cyan)

print("=== AFTER SECOND TRAINING AT DOS ===")
print(cyan)

train_character(cyan)

print("=== AFTER THIRD TRAINING AT DOS ===")
print(cyan)

def ability_unlock(character):
    new_ability = 'Superhuman strength'
    if character['level'] > 7:
        if new_ability not in character['abilities']:
            character['abilities'].append(new_ability)

ability_unlock(cyan)
print(f"New Cyan's abilities: {cyan['abilities']}")

def battle_decision(character):
    if character['energy'] > 80:
        print('Ultimate Attack')
    elif character['energy'] > 40:
        print('Normal Attack')
    else:
        print('Rest')

battle_decision(cyan)

print(cyan)


# 10. Challenge questions
# Attempt these before looking at the answer key.

# Challenge 1 — Data types
# What is the difference between energy = 100 and energy = "100"?
# Ans: The difference between energy = 100 and energy = "100" is their data type, the former is an integer, while the latter is a string

# Challenge 2 — Lists
# If abilities = ["Fire", "Ice", "Wind"], how would you retrieve "Ice"?
# Ans: abilities[1]

# Challenge 3 — Dictionaries
# How would you change a character's energy from 80 to 45 using a dictionary?
# Ans: character['energy'] = 45 

# Challenge 4 — Logic
# What would this code print if level = 5?
# if level > 10:
#     print("Elite")
# elif level >= 5:
#     print("Advanced")
# else:
#     print("Beginner")
# Ans: 'Advanced'


# Challenge 5 — Engineering thinking
# Why is it better to store character abilities inside a list than to create 20 separate variables for 20 abilities?
# Ease of accessibility

#Correction of challenge 5
#technical answer, a list is scalable and far easier to maintain than separate variables, with list, you can iterate over it, add new abilities, 
# delete abilities, search through the list and process all the abilities with the same line of code