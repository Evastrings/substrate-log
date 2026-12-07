# display characters

def display_characters(characters):
    for character in characters:
        print(f"Name: {character['name']}")
        print(f"Energy: {character['energy']}")
        print(f"Level: {round(character['level'], 2)}")
        print('\n')