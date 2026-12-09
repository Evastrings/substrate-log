# produce training report
from combat import calculate_power, calculate_damage

def battle_report(character):
    power = calculate_power(character)
    damage = calculate_damage(power)
    print(f"{character['name']}'s power: {power}")
    print(f"{character['name']}'s damage: {damage}")


if __name__ == '__main__':
    from characters import characters
    for ch in characters:
        # print(ch)
        # print(calculate_power(ch))
        battle_report(ch)