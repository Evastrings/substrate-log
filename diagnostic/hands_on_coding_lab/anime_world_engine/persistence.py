# Persistent Anime Character Database v0.1
#stage 1
import json
# from heroes import heroes

def save_characters(characters):
    with open('characters.json', 'w') as f:
        json.dump(characters, f, indent=4)
    print("characters saved to characters.json")


def load_characters():
    try:
        with open('characters.json', 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return []




# save_characters(heroes)

# print(load_characters())