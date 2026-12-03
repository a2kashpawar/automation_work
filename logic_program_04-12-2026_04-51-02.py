```python
# A tiny mood-reading script for Python beginners!
# Type your name and how your day is going.

print("--- Welcome to the Python Mood Oracle ---")

# Get user input
name = input("What is your name? ")
mood = input("In one word, how are you feeling today? ")

# Give a customized, magical response based on the input length
power_level = len(mood) * 7

print(f"\nGreetings, {name}!")
print(f"Your '{mood}' energy has a mystical power level of {power_level}!")

if power_level > 30:
    print("✨ You are an unstoppable force today! ✨")
else:
    print("🍵 Time for a cozy cup of tea and a great coding session. 🍵")
```
