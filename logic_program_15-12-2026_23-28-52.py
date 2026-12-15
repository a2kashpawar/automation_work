```python
# A tiny mood-reading script for Python beginners!
import random

# Ask for the user's name
name = input("What is your name? ")

# A list of fun, unexpected fortunes
fortunes = [
    "Today, your code will run on the first try!",
    "Beware of infinite loops hiding in your coffee.",
    "A mysterious bug will turn into a brilliant feature.",
    "You will soon master the mighty Print statement.",
    "The syntax gods smile upon you today.",
]

# Pick a random fortune
todays_fortune = random.choice(fortunes)

# Print a personalized, friendly message
print(f"\nHello, {name}!")
print("Your Python Oracle reading for today is:")
print(f"✨ {todays_fortune} ✨")
```
