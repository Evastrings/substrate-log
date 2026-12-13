import json

with open("characters.json", "r") as file:
    cyan = json.load(file)

print(cyan)
print(cyan["name"])
print(cyan["energy"])