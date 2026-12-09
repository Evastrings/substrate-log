from characters import display_characters, characters
from training import calculate_training_cost, can_train, train_character
from combat import calculate_power
from reports import battle_report
# Display all characters.
# Calculate each character's training cost.
# Determine whether each character can train.
# Train eligible characters.
# Calculate their power.
# Produce a final world training report.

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
    },
    {
        "name": "Dragon Boy",
        "energy": 95,
        "level": 3,
        "abilities": ["Dragon Transformation", "Pyrokinesis"],
        "training_count": 0,
        "expenditure": 0
    },
    {
        "name": "Ghostblade",
        "energy": 85,
        "level": 4,
        "abilities": ["High-Speed Slash", "Invisibility"],
        "training_count": 0,
        "expenditure": 0
    },
    {
        "name": "The Johnnies",
        "energy": 80,
        "level": 5,
        "abilities": ["Animal Communication", "Beast Evolution"],
        "training_count": 0,
        "expenditure": 0
    },
    {
        "name": "Loli",
        "energy": 75,
        "level": 6,
        "abilities": ["Mech Suit", "Gadget Engineering"],
        "training_count": 0,
        "expenditure": 0
    },
    {
        "name": "Ahu",
        "energy": 65,
        "level": 8,
        "abilities": ["Shapeshifting", "Power Mimicry"],
        "training_count": 0,
        "expenditure": 0
    },
    {
        "name": "E-Soul",
        "energy": 60,
        "level": 9,
        "abilities": ["Electrokinesis", "Super Speed"],
        "training_count": 0,
        "expenditure": 0
    },
    {
        "name": "Moon",
        "energy": 55,
        "level": 11,
        "abilities": ["Portal Teleportation", "Lunar Blast"],
        "training_count": 0,
        "expenditure": 0
    }
]

display_characters(characters)

for character in characters:
    print(calculate_training_cost(character))
    print(f"Can {character['name']} train?")
    if can_train(character):
        print(f"Yes {character['name']} can train")
    else:
        print(f"No {character['name']} can't train")

for character in characters:
    if can_train(character):
        train_character(character)
        character_power = calculate_power(character)
        print(f"{character['name']} power is {character_power}")
        print('\n')


for character in characters:
    battle_report(character)
    print('\n')


# display_characters(characters)