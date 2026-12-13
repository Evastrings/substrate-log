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
energy = int(input("Enter character's level: "))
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
    content = f.read()

print(content)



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