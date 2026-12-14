# Persistent Anime Character Database v0.1
#Stage 2

from persistence import save_characters, load_characters



characters = load_characters()
print(characters)

print(len(characters))

for character in characters:
    print(f"Name: {character['name']}\nEnergy: {character['energy']}\nLevel: {character['level']}")

characters[0]["energy"] = 25

save_characters(characters)