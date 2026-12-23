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

# Exercise 3 — Scope
world_name = "Aetheria"

def create_city():
    city_name = "Skyhaven"
    print(world_name)
    print(city_name)

create_city()

print(world_name)

# Answer:
# 1. Which variable is global? Ans: world_name
# 2. Which variable is local? Ans city_name
# 3. Why can create_city() access world_name? Ans create_city() can access world_name because it's a global variable
# 4. What happens if you try to print city_name outside the function? Ans it would give a 'city_name' not defined error

# Exercise 4 — Function composition
# def calculate_power(character):
#     power = character['energy'] * 2
#     return power

def calculate_damage(character):
    damage = calculate_power(character) + 50
    return damage

def battle_report(character):
    power = calculate_power(character)
    damage = calculate_damage(power)
    print(f"{character['name']}'s power: {power}")
    print(f"{character['name']}'s damage: {damage}")

# Exercise 5 — Decomposition
# Take your Week 2 training simulation.

# Separate its responsibilities into at least these functions:
# - display_character()
# - calculate_training_cost()
# - can_train()
# - train_character()
# - simulate_training()

# Exercise 6 — Modular thinking
# Design a file structure for an anime world simulation that will eventually manage:
# - Characters.
# - Cities.
# - Training.
# - Abilities.
# - Weather.
# - World events.

# anime_world_simulation/ 
# character.py -> contains functions that relates to character info, 
# city.py -> functions about environments, geography, buildings etc
# training.py -> specific funtion for imrpoving character abilitities, determining if they can train, level up, pass challenges
# ability.py -> contains info and tools to manipulate character's ability in the world
# weather.py #contains function about weather, info about specific weather coditonis, possible event it might trigger
# world_event.py -> contains functions that relates to events, sequences that'll happen in that world