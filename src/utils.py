import random

FIRST_NAMES = ["Miles", "Tristan", "Brandon", "Devin", "Malik", "Caleb", "Jabari", "Isaiah"]
LAST_NAMES = ["Miller", "Harris", "Thompson", "Garcia", "Thomas", "Wilson", "Anderson", "White", "Moore", "Jackson"]

def generate_unique_rookie_name(existing_names):
    while True:
        name = f"{random.choice(FIRST_NAMES)} {random.choice(LAST_NAMES)}"
        if name not in existing_names:
            existing_names.add(name)
            return name