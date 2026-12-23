# [ ] Exercise 1: String manipulation
# Given name = '  lucky cyan  ', clean the whitespace, convert the name to title case, and print the number of characters.
given_name = ' lucky cyan '
cleaned_name = given_name.strip()
cleaned_name = cleaned_name.title()
print(len(cleaned_name))

# [ ] Exercise 2: Dialogue analyzer
# Create a dialogue variable. Check whether it contains 'battle' and replace that word with 'training'.
dialogue = "an energetic battle angel with a love of music and the courage to chase her dreams"
if 'battle' in dialogue:
    dialogue = dialogue.replace('battle', 'training')
    print(dialogue)

# [ ] Exercise 3: User input
# Ask a user for a character name, energy, and level. Convert numerical inputs to the correct types and print a formatted character profile.
character_name =  input("Enter character's name: ")
energy = int(input("Enter character's energy: "))
level = float(input("Enter character's level: "))

print(f"Here is your character's stat:\nName: {character_name}\nEnergy: {energy}\nLevel: {level}")


# [ ] Exercise 4: Text file
# Write three anime character names into a text file, then read the file and print each name separately.
ch1 = 'Lucky Cyan'
ch2 = 'Makise Kurisu'
ch3 = 'Hero X'

with open('anime_character.txt', 'w') as f:
    for character in [ch1, ch2, ch3]:
        f.write(f"{character}\n")

with open('anime_character.txt', 'r') as f:
    for line in f:
        print(line.strip())
    # content = f.read()

# print(content)



# [ ] Exercise 5: JSON serialization
# Create a dictionary containing a character's name, energy, level, and abilities. Save it to JSON and load it back.

import json
hero = {
    "name": "Lucky Cyan",
    "energy": 75,
    "level": 7,
    "abilities": ["Trust", "Good luck"] 
}

with open("cyan.json", 'w') as f:
    json.dump(hero, f, indent=4 )

with open("cyan.json", 'r') as f:
    cyan = json.load(f)

print(cyan)

# [ ] Exercise 6: Multiple characters
# Save a list containing at least three character dictionaries into JSON. Load it and display each character's name and energy.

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
    }
]

with open('characters_list.json', 'w') as f:
    json.dump(characters, f, indent=4)

with open('characters_list.json', 'r') as f:
    loaded_characters = json.load(f)

for charac in loaded_characters:
    print(f"Name: {charac['name']}\nEnergy: {charac['energy']}")