```python
# A tiny mood-reading script for Python beginners!
# Type in your name and how your day is going.

print("--- Welcome to the Python Mood Oracle ---")

# Get user input
name = input("What is your name? ")
mood = input(
    "How is your day going? (Type words like: great, tired, learning): "
).lower()

# Check the mood using basic logic and give a unique response
if "great" in mood or "good" in mood:
    print(f"\nAwesome, {name}! Keep that positive energy rolling! 🚀")
elif "tired" in mood or "sleepy" in mood:
    print(f"\nTime for a coffee or a nap, {name}. Take it easy! ☕")
elif "learning" in mood or "code" in mood:
    print(f"\nLook at you go, {name}! You're leveling up your brain today! 🧠✨")
else:
    print(f"\nThanks for sharing, {name}. Whatever your day holds, you've got this! 🌟")
```
