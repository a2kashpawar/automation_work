```python
# A magical Python script for beginners!
# This script creates a custom mood-based greeting.

print("--- Welcome to the Mood Oracle ---")

# Ask the user for their name and current feeling
user_name = input("What is your name? ")
user_mood = input("How are you feeling right now? (e.g., happy, tired, excited): ")

# Convert the mood to lowercase to make checking easier
user_mood = user_mood.lower()

# Use conditional statements to give a unique response
if "happy" in user_mood:
    print(f"That's wonderful, {user_name}! Keep spreading that sunshine! ☀️")
elif "tired" in user_mood:
    print(f"Take it easy today, {user_name}. You deserve a good rest! ☕")
elif "excited" in user_mood:
    print(f"Awesome! Channel that energy, {user_name}, you're unstoppable! 🚀")
else:
    print(
        f"Thanks for sharing, {user_name}. Whatever you're feeling, you've got this! ✨"
    )

print("-----------------------------------")
```
