```python
# A simple "Mood-Based Secret Message Generator" for beginners.
# It uses basic variables, input, conditionals, and random choices.

import random

print("--- Welcome to the Secret Mood Message Generator! ---")

# Get user's name and mood
name = input("What is your name? ")
mood = input("How are you feeling today? (happy, tired, excited, or stressed): ").lower()

# Lists of secret encouraging messages based on mood
happy_messages = [
    "Keep shining! Your positivity is contagious.",
    "That's awesome! Go share that joy with someone else today.",
]

tired_messages = [
    "Even stars need the night to shine. Take a well-deserved break!",
    "Brew some tea, put your feet up, and rest easy.",
]

excited_messages = [
    "Channel that energy into building something amazing!",
    "Woohoo! The world is your playground right now.",
]

stressed_messages = [
    "Take a deep breath in... and let it out. You've got this.",
    "Break your big tasks into tiny steps. One thing at a time.",
]

default_messages = [
    "Every day is a fresh start. Make it count!",
    "You are capable of wonderful things.",
]

# Pick the right message list using simple if/elif/else statements
if mood == "happy":
    secret_message = random.choice(happy_messages)
elif mood == "tired":
    secret_message = random.choice(tired_messages)
elif mood == "excited":
    secret_message = random.choice(excited_messages)
elif mood == "stressed":
    secret_message = random.choice(stressed_messages)
else:
    # If the user types something unexpected
    secret_message = random.choice(default_messages)

# Print the personalized result
print("\n" + "=" * 50)
print(f"Hello, {name.capitalize()}! Your secret message for today is:")
print(f"✨ {secret_message} ✨")
print("=" * 50)
```
