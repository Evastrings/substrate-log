# training cost
# can train

def calculate_training_cost(character):
    cost = 20 + (5 * character['training_count'])
    return cost

def can_train(character):
    return character['energy'] < calculate_training_cost(character)