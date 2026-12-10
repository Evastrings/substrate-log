from characters import display_characters, characters
from training import calculate_training_cost, can_train, train_character, simulate_training
from combat import calculate_power
from reports import battle_report
# Display all characters.
# Calculate each character's training cost.
# Determine whether each character can train.
# Train eligible characters.
# Calculate their power.
# Produce a final world training report.

tests = [
    {
        'name': 'Test A',
        'energy': 10,
        'training_count': 0
    },
    {
        'name': 'Test B',
        'energy': 20,
        'training_count': 0
    },
    {
        'name': 'Test C',
        'energy': 25,
        'training_count': 1
    }
]

for test in tests:
    print(calculate_training_cost(test))
    print(f"Can {test['name']} train?")
    if can_train(test):
        print(f"Yes {test['name']} can train")
    else:
        print(f"No {test['name']} can't train")


display_characters(characters)

for character in characters:
    print(calculate_training_cost(character))
    print(f"Can {character['name']} train?")
    if can_train(character):
        print(f"Yes {character['name']} can train")
    else:
        print(f"No {character['name']} can't train")

# for character in characters:
#     if can_train(character):
#         train_character(character)
#         character_power = calculate_power(character)
#         print(f"{character['name']} power is {character_power}")
#         print('\n')

simulate_training(characters)

for character in characters:
    battle_report(character)
    print('\n')


# display_characters(characters)