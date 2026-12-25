```python
# A simple "Robot Name Generator" for beginners!
import random

# Lists of silly words to combine
prefixes = ["Cyber", "Mega", "Super", "Dr.", "Captain", "Pixel"]
suffixes = ["Bot", "Tron", "Beep", "Gizmo", "Byte", "Spark"]

print("--- Welcome to the Robot Factory! ---")

# Ask the user for their favorite number
user_number = input("Enter your favorite number: ")

# Generate a random robot name
random_prefix = random.choice(prefixes)
random_suffix = random.choice(suffixes)

robot_name = f"{random_prefix}-{random_suffix}-{user_number}"

# Print the result
print("\nBeep Boop! Your official robot name is:")
print(robot_name)
```
