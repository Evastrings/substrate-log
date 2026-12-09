def calculate_power(character):
    power = character['energy'] * 2
    return power

def calculate_damage(power):
    damage = power + 50
    return damage

if __name__ == '__main__':
    from characters import characters
    for ch in characters:
        print(ch)
        print(calculate_power(ch))
        print('\n')
        print(calculate_damage(ch))
        # battle_report(ch)