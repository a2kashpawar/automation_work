```python
# Mood-Based Time Machine Simulator
# A beginner-friendly Python script that takes your current mood 
# and sends you to a randomly generated futuristic year!

import random

print("--- Welcome to the Mood Time Machine ---")

# Get user input
name = input("What is your name? ")
mood = input("How are you feeling right now? (e.g., happy, stressed, bored): ")

# Generate a random future year between 2100 and 3000
future_year = random.randint(2100, 3000)

# A simple decision structure based on mood length
if len(mood) > 5:
    destination = "a floating neon city in the clouds."
else:
    destination = "a peaceful underground botanical utopia."

# Display the final result using f-strings
print("\n" + "="*40)
print(f"Calibrating circuits for {name}...")
print(f"Because you feel '{mood}', you have been warped to the year {future_year}!")
print(f"Your new home: {destination}")
print("="*40)
```
