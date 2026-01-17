import os
import random

CHARACTERS = ["Arin", "Lena", "Doran", "Mira"]

ACTIONS = [
    "led an army into battle",
    "fought bravely",
    "commanded the guards",
    "joined the rebellion",
    "defended the city"
]

AVOIDANCE = [
    "feared violence",
    "avoided conflict",
    "refused to fight",
    "hated authority",
    "distrusted leaders"
]

def generate_story(char, contradict=True):
    story = []
    story.append(f"{char} grew up in a peaceful village.")
    story.append(f"{char} {random.choice(AVOIDANCE)}.")

    if contradict:
        story.append("Years later, war broke out.")
        story.append(f"{char} {random.choice(ACTIONS)}.")
        story.append(f"{char} became a respected leader.")
    else:
        story.append(f"{char} lived quietly and never fought.")

    return "\n".join(story)

def generate_backstory(char):
    return f"{char} {random.choice(AVOIDANCE)} and never wanted power."

def generate_dataset(n=5):
    os.makedirs("data/stories", exist_ok=True)
    os.makedirs("data/backstories", exist_ok=True)

    for i in range(1, n + 1):
        char = random.choice(CHARACTERS)
        contradict = random.choice([True, False])

        with open(f"data/stories/{i}.txt", "w", encoding="utf-8") as f:
            f.write(generate_story(char, contradict))

        with open(f"data/backstories/{i}.txt", "w", encoding="utf-8") as f:
            f.write(generate_backstory(char))

if __name__ == "__main__":
    generate_dataset(10)
