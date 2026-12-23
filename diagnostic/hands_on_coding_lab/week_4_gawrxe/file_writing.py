# file = open("character.txt", "w")

file = open("character.txt", "w")

file.write("Lucky Cyan\n")
file.write("Energy: 80\n")
file.write("Level: 8\n")

file.close()

file = open("character.txt", "a")

file.write("Lucky Cyan\n")
file.write("Energy: 80\n")
file.write("Level: 8\n")

file.close()

