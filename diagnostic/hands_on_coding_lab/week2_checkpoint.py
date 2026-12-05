characters = [
    {
        "name": "Cyan",
        "energy": 10,
        "training_count": 0,
        "next_training_cost": 0
    },
    {
        "name": "Shadow",
        "energy": 100,
        "training_count": 0,
        "next_training_cost": 0
    }
]

def train_character(character):
    next_training_cost = 20 + (5 * character['training_count'])
    if character['energy'] < next_training_cost:
        print("Training Failed")
    else:
        print("Training Successful")
        character['training_count'] += 1
        character['energy'] -= next_training_cost
        character['next_training_cost'] = 20 + (5 * character['training_count'])



# for character in characters:
#     character['next_training_cost'] = 20 + (5 * character['training_count'])
#     print(character['name'])
#     while(any(characterr['energy'] >= characterr['next_training_cost'] for characterr in characters)):
#         train_character(character)
#         # break

# print("======FINAL STATE AFTER SIMULATION======")
# print(characters)
# print(any(characterr['energy'] >= characterr['next_training_cost'] for characterr in characters))

# for character in characters:
#     character['next_training_cost'] = 20 + (5 * character['training_count'])
#     print(character['name'])
#     while(any(characterr['energy'] >= characterr['next_training_cost'] for characterr in characters)):
#         train_character(character)
#         break

# print("======FINAL STATE AFTER SIMULATION======")
# print(characters)
# print(any(characterr['energy'] >= characterr['next_training_cost'] for characterr in characters))

# for character in characters:
#     character['next_training_cost'] = 20 + (5 * character['training_count'])
#     print(character['name'])
#     while(any(characterr['energy'] >= characterr['next_training_cost'] for characterr in characters)):
#         train_character(character)
        
        

# print("======FINAL STATE AFTER SIMULATION======")
# print(characters)
# print(any(characterr['energy'] >= characterr['next_training_cost'] for characterr in characters))


for character in characters:
    character['next_training_cost'] = 20 + (5 * character['training_count'])
    print(character['name'])
    # while(any(characterr['energy'] >= characterr['next_training_cost'] for characterr in characters)):
    while(character['energy'] >= character['next_training_cost']):
        train_character(character)
        
        

print("======FINAL STATE AFTER SIMULATION======")
print(characters)
print(any(characterr['energy'] >= characterr['next_training_cost'] for characterr in characters))


# for character in characters:
#     character['next_training_cost'] = 20 + (5 * character['training_count'])
#     print(character['name'])
#     while(any(characterr['energy'] >= characterr['next_training_cost'] for characterr in characters)):
#         train_character(character)
        

# print("======FINAL STATE AFTER SIMULATION======")
# print(characters)
# print(any(characterr['energy'] >= characterr['next_training_cost'] for characterr in characters))


# Your mission:
# 1. Initialize their next training costs.
# 2. Run the simulation.
# 3. Ensure Cyan never trains.
# 4. Ensure Shadow trains until unable to continue.
# 5. Ensure the simulation terminates.
# 6. Explain why your termination condition works.