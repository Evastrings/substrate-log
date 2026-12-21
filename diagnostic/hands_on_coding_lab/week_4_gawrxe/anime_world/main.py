# Persistent Anime Character Database v0.1
#Stage 2

from persistence import save_characters, load_characters



characters = load_characters()
# print(characters)

# print(len(characters))

# for character in characters:
#     print(f"Name: {character['name']}\nEnergy: {character['energy']}\nLevel: {character['level']}")


save_characters(characters)

# What would you like to do?
# 1. View all characters

# 2. Add a new character

# 3. Update a character's energy

# 4. Save and exit
selected = ""
while selected != "4":
    selected = input(
            "What would you like to do?\n"
            "\t1. View all characters\n"
            "\t2. Add a new character\n"
            "\t3. Update a character's energy\n"
            "\t4. Save and exit\n"
        )
    if selected == "1":
        for character in characters:
            print(f"Name: {character['name']}\nEnergy: {character['energy']}\nLevel: {character['level']}")
            print('\n')
        print("Characters successfully displayed")
        print('\n')

    elif selected == "2":
        character['name'] = input("Enter character's name: ")

        try:
            character['energy'] = int(input("Enter character's energy: "))
        except ValueError:
            print("Character's energy must be a whole number")

        try:
            character['level'] = float(input("Enter character's level: "))
            character['level'] = round(character['level'], 2)
        except ValueError:
            print("Character's energy must be float")

        character['abilities'] = []
        character['training_count'] = 0
        character['training_cost'] = 0

        save_characters(characters)
        characters = load_characters()

        print("New character added")
        print('\n')

    elif selected == "3":
        check_character = input("Which charater's energy do you want to update: ")
        names = []
        for character in characters:
            names.append(character['name'])
        if check_character not in names:
            print("Character does not exist")
        else:
            try:
                character['energy'] = int(input("Enter Character's new energy: "))
            except ValueError:
                print("Character's energy must be whole number")

        save_characters(characters)
        characters = load_characters()
        print("Character's energy successfully updated")


    
        
        

print("Save and exit successful")


