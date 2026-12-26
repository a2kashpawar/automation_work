```python
# Mood Ring Simulator
# A tiny script that guesses your "digital aura" based on your name!

import random

# Get the user's name
name = input("What is your name? ")

# A list of unique digital moods
moods = [
    "✨ Cosmic Chaos",
    "🚀 Infinite Caffeine",
    "🌿 Peaceful potato",
    "⚡ Cybernetic Sorcerer",
    "🦄 Glitter Storm",
]

# Pick a random mood and lucky number
current_mood = random.choice(moods)
lucky_number = len(name) * 7

# Print the fun result
print(f"\nHello, {name}!")
print(f"Your current digital aura is: {current_mood}")
print(f"Your lucky debugging number today is: {lucky_number}")
```
