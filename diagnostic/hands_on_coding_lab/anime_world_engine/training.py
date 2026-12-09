# training cost
# can train

def calculate_training_cost(character):
    cost = 20 + (5 * character['training_count'])
    return cost

def can_train(character):
    return character['energy'] > calculate_training_cost(character)

def train_character(character):
    next_training_cost = calculate_training_cost(character)
    if can_train(character):
        character['training_count'] += 1
        character['energy'] -= next_training_cost
        character['next_training_cost'] = calculate_training_cost(character)
    else:
        print("Training Failed")


if __name__ == '__main__':
    from main import characters, display_characters
    for character in characters:
        print(calculate_training_cost(character))
        print(can_train(character))

    display_characters(characters)




    # print("Training Successful")
    # if character['energy'] < next_training_cost:
        #     print("Training Failed")