# Upgrade Lucky Cyan's Character State Engine into a system capable of managing and training multiple characters.

characters = [
    {
        "name": "Queen",
        "energy": 70,
        "level": 2,
        "abilities": ["Summoning", "Alteration"],
        "training_count": 0,
        "expenditure": 0
    },

    {
        "name": "Hero X",
        "energy": 100,
        "level": 1,
        "abilities": ["Dimensional Travel", "2D to 3D", "3D to 2D"],
        "training_count": 0,
        "expenditure": 0
    },

    {
        "name": "Nice",
        "energy": 30,
        "level": 10,
        "abilities": ["Flight", "Enhanced Speed"],
        "training_count": 0,
        "expenditure": 0
    },

    {
        "name": "Lucky Cyan",
        "energy": 100,
        "level": 7,
        "abilities": ["Trust", "Good luck"],
        "training_count": 0,
        "expenditure": 0
    },

    {
        "name": "Shadow",
        "energy": 80,
        "level": 5,
        "abilities": ["Darkness", "Shadow step"],
        "training_count": 0,
        "expenditure": 0
    },

    {
        "name": "Luna",
        "energy": 90,
        "level": 6,
        "abilities": ["Moonlight", "Healing"],
        "training_count": 0,
        "expenditure": 0
    }
]
def display_character(character):
    """ Displays the Name, Energy and Level of Characters"""
    print(f"Name: {character['name']}")
    print(f"Energy: {character['energy']}")
    print(f"Level: {round(character['level'], 2)}")
    # print(f"Abilities: {character['abilities']}")
    print('\n')


def train_character(character):
    expenditure = 20 + (5 * character['training_count'])
    
    if character['energy'] < expenditure:
        print("Training Failed")
    else:
        print("Training Successful")
        character['energy'] -= expenditure
        character['training_count'] += 1
        character['level'] += 0.2
        character['level'] = round(character['level'], 2)

        character['expenditure'] = 20 + (5 * character['training_count'])

for character in characters:
    display_character(character)

for character in characters:
    train_character(character)

print(characters)


i = 0
while not (all(ch['energy'] < ch['expenditure'] for ch in characters)):
    print(f"THIS IS I{i}")
    if i == len(characters):
        i = 0

    train_character(characters[i])
    i += 1
    print(characters)
    

print("====FINAL STATE")
print(characters)

# OR 

# for character in characters:
#     while(character['energy'] >= character['expenditure']):
#         train_character(character)
#     print(character)


# print("====FINAL STATE")
# print(characters)


















print("==== EXERCISES AND CHALLENGES =====")

# EXERCISES AND CHALLENGES

# Exercise 1 — Counting
# Write a loop that prints numbers from 1 to 20.
for i in range(1, 21):
    print(i)


# Exercise 2 — Ability iteration
# Given:
abilities = ["Fire", "Water", "Wind", "Lightning"]
# Display every ability using a loop.
for ability in abilities:
    print(ability)

# Exercise 3 — Energy consumption
# Start with 100 energy. Use a loop to subtract 10 energy per training session until energy reaches zero.
energy = 100

while energy > 0:
    print(energy)
    energy -= 10

# Exercise 4 — Conditional iteration
# Given:
characters = ["Cyan", "Shadow", "Luna", "Nova"]
# Display every character except Shadow using continue.
for character in characters:
    if character == 'Shadow': #or if character != 'Shadow':     print(character)
        continue
    print(character)

# Exercise 5 — Finding a character
# Iterate through a character list and use break when you find Luna.
for character in characters:
    if character == 'Luna':
        print(f"Found {character}")
        break


# Exercise 6 — Debugging
# Find and correct the errors:
# energy = 100while energy > 0    print("Training")    energy = energy - 20
energy = 100

while energy > 0:
    print("Training")
    energy = energy - 20


# 8. Challenge questions
# These are designed to test your understanding rather than your ability to memorize syntax.

# Try answering without searching.

# 1. What is the difference between a for loop and a while loop? Give an anime-world example of each.
# a for loop is used when we know the amount of iterations that's needed to be the done, while a 'while' loop is used when the amount of iterations is unknown
# correction for precision:
# A for loop iterates over an iterable, while a while loop repeats while a condition is true

# 2. Why can an infinite loop become dangerous in a large simulation system?
# an infinite loop becomes dangerous in a large simulation system because it the loop never ends and can end up crashing the system
# correction for precision:
# an infinite loop becomes dangerous in a large simulation system because it consume resources, never terminates and blocks other operations

# 3. What happens when you modify a list while iterating over it? Why can this cause bugs?
# modifying a list while iterating over it can lead to a situation where the loop never ends in case where we keep adding to the list or the amount of 
# iterations is cut by half because we keep removing from the list therefore the loop end up not working as intended
# correction for precision:
# Modifying a list during iterations can cause elements to be skipped or processed unexpectedly

# 4. Suppose you have 10,000 characters. Why is using a loop better than writing 10,000 individual function calls?
# a loop is better than writing 10000 individual function calls because it's more efficient and easier to modify, supposse we wanted to change something in the characters,
# that would mean rewriting the same code 10000 times, whereas it could be done with a for loop in a fraction of seconds
# correction for precision:
# loops reduce repetition, it improves maintainability and allows improvement to scale

# 5. How would you design a system that trains every character but stops training characters whose energy reaches zero?
# I'd use a while loop that keeps on depleting the character's energy until energy > 0 turns False
# correction for precision:
# iterate over the character, check their energy and only implement training for eligible characters















# print("===CONDITION===")
#     print(all(ch['energy'] < ch['expenditure'] for ch in characters))