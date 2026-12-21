# Persistent Anime Character Database v0.1
#Stage 2

from persistence import save_characters, load_characters



characters = load_characters()

selected = ""


valid_selection = ['1', '2', '3', '4']
while selected != "4":
    selected = input(
            "What would you like to do?\n"
            "\t1. View all characters\n"
            "\t2. Add a new character\n"
            "\t3. Update a character's energy\n"
            "\t4. Save and exit\n"
        )
    if selected not in valid_selection:
        print(f"Enter a valid selection {valid_selection}")
        print('\n')
    if selected == "1":
        for character in characters:
            print(f"Name: {character['name']}\nEnergy: {character['energy']}\nLevel: {character['level']}")
            print('\n')
        print("Characters successfully displayed")
        print('\n')

    elif selected == "2":
        new_character = {
            "name": None,
            "energy": None,
            "level": None,
            "abilities": [],
            "training_count": 0,
            "training_cost": 0
        }
        new_character['name'] = input("Enter character's name: ")

        energy = None
        while not (isinstance(energy, int)) or (energy < 0):
            try:
                energy = int(input("Enter character's energy: "))
                new_character['energy'] = energy
            except ValueError:
                print("Character's energy must be whole number")
                print('\n')
        

        level = None
        while not (isinstance(level, float)) or (level < 0):
            try:
                level = float(input("Enter character's level: "))
                level = round(level, 2)
                new_character['level'] = level
            except ValueError:
                print("Character's level must be float")
                print('\n')
        

        characters.append(new_character)

        print("New character added")
        print('\n')

    elif selected == "3":
        check_character = ""
        names = []
        new_energy = ""

        for ch in characters:
            names.append(ch['name'])

        while check_character not in names:
            check_character = input("Which charater's energy do you want to update: ")
            if check_character not in names:
                print("Character does not exist")
                print('\n')

            
        for character in characters:
            if character['name'] == check_character:
                while not isinstance(new_energy, int) or new_energy < 0:
                    try:
                        new_energy = int(input("Enter Character's new energy: "))
                        character['energy'] = new_energy
                    except ValueError:
                        print("Character's energy must be whole number")
                        print('\n')



        print("Character's energy successfully updated")
        print('\n')


    
        
        
save_characters(characters)
print("Save and exit successful")


        # try:
            # new_character['energy'] = int(input("Enter character's energy: "))
        # except ValueError:
            # print("Character's energy must be a whole number")