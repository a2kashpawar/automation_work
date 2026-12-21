```python
# A magical fortune cookie generator for beginners!
import random

# A list of mysterious fortunes
fortunes = [
    "A bug in your code today is a feature tomorrow.",
    "You will soon discover the power of the print statement.",
    "A hot cup of coffee will unlock hidden programming skills.",
    "Your future looks as bright as an unclosed HTML tag.",
    "An unexpected error will lead you to greatness."
]

print("--- Welcome to the Python Fortune Cookie ---")
name = input("What is your name, traveler? ")

# Pick a random fortune from the list
my_fortune = random.choice(fortunes)

# Deliver the message
print(f"\n{name}, the digital oracle says:")
print(f"✨ {my_fortune} ✨")
```
