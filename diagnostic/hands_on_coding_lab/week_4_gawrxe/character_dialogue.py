name = "lucky cyan"
dialogue_1 = "I want to become a normal person. One who makes mistakes. That's my true self, after all."
dialogue_2 = "an energetic battle angel with a love of music and the courage to chase her dreams"
dialogue_3 = "Define my own color."
dialogue_4 = "This is the choice of Stein's gate"
name_title_case = name.title()

print(name)
print(name_title_case)

for dialogue in [dialogue_1, dialogue_2, dialogue_3, dialogue_4]:
    if "battle" in dialogue:
        print(f"battle detected in \"{dialogue}\"")


# print(dialogue_1)
# dialogue_1.title()
# print(dialogue_1.upper())

# dialogue_1.upper()
# print(dialogue_1)