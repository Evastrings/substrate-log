# Anime World Engine — Version 0.3
# Mission

# Build a small, modular anime-world simulation that manages multiple characters and their training activities.

# Your simulation must be designed so that new systems can be added without rewriting everything.
# Initial character data
# Use these characters as your starting database:
# characters = [    {        "name": "Lucky Cyan",        "energy": 100,        "level": 7,        "training_count": 0    },    {        "name": "Shadow",        "energy": 60,        "level": 5,        "training_count": 0    },    {        "name": "Luna",        "energy": 80,        "level": 6,        "training_count": 0    }]


# Required functionality
# Your program should:
# 1. Display all characters.
# 2. Calculate each character's training cost.
# 3. Determine whether each character can train.
# 4. Train eligible characters.
# 5. Calculate their power.
# 6. Produce a final world training report.
# Engineering requirements
# - Use at least six functions.
# - Use parameters and return values appropriately.
# - Avoid unnecessary global variables.
# - Each function should have a clear responsibility.
# - Avoid duplicating calculations.
# - Use loops to process all characters.
# - Keep the main simulation function readable.
# Expected architecture
# anime_world_engine/
# │
# ├── main.py
# ├── characters.py
# ├── training.py
# ├── combat.py
# └── reports.py

# You can initially build everything in one file, then separate it into modules once the functions work.

# Important: Do not implement everything at once. Build one function, test it, then connect it to the next.
# see-folder $ it's own repo