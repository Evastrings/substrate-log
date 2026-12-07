#Function Design, Scope, Decomposition & Modular Thinking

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


# exercise 1
def calculate_training_cost(character):
    cost = 20 + (5 * character['training_count'])
    return cost

# Exercise 2 — Return values
def calculate_power(character):
    power = character['energy'] * 2
    return power
cyan_power = calculate_power(characters[3])
print(cyan_power)