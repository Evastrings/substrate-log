# Exercise 5 week 3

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
    }
]
def display_character(character):
    """ Displays the Name, Energy and Level of Characters"""
    print(f"Name: {character['name']}")
    print(f"Energy: {character['energy']}")
    print(f"Level: {round(character['level'], 2)}")
    # print(f"Abilities: {character['abilities']}")
    print('\n')


def calculate_training_cost(character):
    cost = 20 + (5 * character['training_count'])
    return cost


def can_train(character):
    return character['energy'] < calculate_training_cost(character)


def train_character(character):
    cost = calculate_training_cost(character)

    if not can_train(character):
        return False

    character["energy"] -= cost
    character["training_count"] += 1
    character["level"] = round(
        character["level"] + 0.2, 2
    )

    return True

for character in characters:
    display_character(character)

for character in characters:
    train_character(character)

print(characters)


def simulate_training(characters):
    while any(can_train(character) for character in characters):
      for character in characters:
        if can_train(character):
            train_character(character)
    # while not (all(ch['energy'] < ch['expenditure'] for ch in characters)):
    #     # print(f"THIS IS I{i}")
    #     if i == len(characters):
    #         i = 0

    #     train_character(characters[i])
    #     i += 1

  
    # print(characters)


simulate_training(characters)

print("====FINAL STATE")
print(characters)

















# def train_character(character):
    # expenditure = calculate_training_cost(character)
    
    # if can_train(character):
    #     print("Training Failed")
    # else:
    #     print("Training Successful")
    #     character['energy'] -= expenditure
    #     character['training_count'] += 1
    #     character['level'] += 0.2
    #     character['level'] = round(character['level'], 2)

    #     character['expenditure'] = calculate_training_cost(character)
# display_character()

# 
# train_character()
# 

"""
[
  {
    "name": "Queen",
    "energy": 25,
    "level": 2.4,
    "abilities": [
      "Summoning",
      "Alteration"
    ],
    "training_count": 2,
    "expenditure": 30
  },
  {
    "name": "Hero X",
    "energy": 25,
    "level": 1.6,
    "abilities": [
      "Dimensional Travel",
      "2D to 3D",
      "3D to 2D"
    ],
    "training_count": 3,
    "expenditure": 35
  },
  {
    "name": "Nice",
    "energy": 10,
    "level": 10.2,
    "abilities": [
      "Flight",
      "Enhanced Speed"
    ],
    "training_count": 1,
    "expenditure": 25
  },
  {
    "name": "Lucky Cyan",
    "energy": 25,
    "level": 7.6,
    "abilities": [
      "Trust",
      "Good luck"
    ],
    "training_count": 3,
    "expenditure": 35
  },
  {
    "name": "Shadow",
    "energy": 5,
    "level": 5.6,
    "abilities": [
      "Darkness",
      "Shadow step"
    ],
    "training_count": 3,
    "expenditure": 35
  },
  {
    "name": "Luna",
    "energy": 15,
    "level": 6.6,
    "abilities": [
      "Moonlight",
      "Healing"
    ],
    "training_count": 3,
    "expenditure": 35
  }
]

"""