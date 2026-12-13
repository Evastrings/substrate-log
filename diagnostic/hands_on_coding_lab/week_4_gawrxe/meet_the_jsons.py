import json

# cyan = {
#     "name": "Lucky Cyan",
#     "energy": 80,
#     "level": 8,
#     "abilities": ["Trust", "Good luck"]
# }

# me = {
#     "name": "Lucky Cyan",
#     "energy": 80,
#     "level": 8,
#     "abilities": [
#         "Trust",
#         "Good luck"
#     ]
# }

# print(cyan)
# print(me)

# print(cyan == me)

# import json

cyan = {
    "name": "Lucky Cyan",
    "energy": 80,
    "level": 8,
    "abilities": ["Trust", "Good luck"]
}

with open("characters.json", "w") as file:
    json.dump(cyan, file, indent=4)

    