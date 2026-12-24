```python
# A tiny, unique Python script for beginners!
# This script creates a custom "secret agent" name based on your favorite color and animal.

print("--- Secret Agent Name Generator ---")

# Ask the user for two inputs
color = input("Enter your favorite color: ")
animal = input("Enter your favorite animal: ")

# Combine the inputs into a fun agent name
# .capitalize() makes sure the first letter is uppercase
agent_name = "Agent " + color.capitalize() + " " + animal.capitalize()

# Print the result with some flair
print("\nMission Accepted.")
print("Your undercover code name is:", agent_name)
```
