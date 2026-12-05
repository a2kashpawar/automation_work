```python
# A tiny mood-reading script for Python beginners!
# Type your name and current feeling, and let the computer reply.

print("--- Welcome to the Mood Oracle ---")

# Get input from the user
user_name = input("What is your name? ")
user_mood = input("How are you feeling right now? (e.g., happy, tired, excited): ")

# Clean up the input (make it lowercase) so it's easier to check
user_mood = user_mood.lower()

# Make a decision based on the mood using if/elif/else
if "happy" in user_mood or "great" in user_mood:
    print(f"\nThat's awesome, {user_name}! Keep spreading those good vibes! ☀️")
elif "tired" in user_mood or "sleepy" in user_mood:
    print(f"\nTime for a coffee or a nap, {user_name}. Take it easy today! ☕")
elif "code" in user_mood or "python" in user_mood:
    print(
        f"\nAh, a true programmer! Keep experimenting, {user_name}. You're doing great! 🐍"
    )
else:
    print(
        f"\nThanks for sharing, {user_name}. Whatever you're feeling, you've got this! ✨"
    )
```
