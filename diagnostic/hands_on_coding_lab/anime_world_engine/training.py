# training cost
# can train

def calculate_training_cost(character):
    cost = 20 + (5 * character['training_count'])
    return cost

def can_train(character):
    return character['energy'] >= calculate_training_cost(character)

def train_character(character):
    next_training_cost = calculate_training_cost(character)
    if can_train(character):
        character['training_count'] += 1
        character['energy'] -= next_training_cost
        character['next_training_cost'] = calculate_training_cost(character)
        character['level'] += 0.2
        character['level'] = round(character['level'], 2)
        return True
    else:
        return False
    
def simulate_training(characters):
    while any(can_train(character) for character in characters):
        for character in characters:
            if can_train(character):
                train_character(character)





