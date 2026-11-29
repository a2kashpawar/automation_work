```python
# This script creates a simple, repeating character pattern.

# Ask the user for a single character they want to use in their pattern.
# The input() function gets text from the user.
pattern_char = input("Enter a character to build your pattern (e.g., *, #, @): ")

# --- Input Validation (optional but good practice) ---
# Check if the user entered anything. If not, use a default character.
if not pattern_char:
    print("No character entered. Using '*' as default.")
    pattern_char = '*'
# Take only the first character if the user entered more than one.
elif len(pattern_char) > 1:
    print(f"You entered multiple characters. Using only the first one: '{pattern_char[0]}'")
    pattern_char = pattern_char[0]
# --- End of Input Validation ---

# Ask the user for the number of times they want the pattern to repeat.
# We use a try-except block to handle cases where the user might not enter a valid number.
try:
    # Convert the user's input (which is a string) into an integer (whole number).
    num_repetitions = int(input("How many times should the pattern repeat (e.g., 3, 5, 10)? "))
except ValueError:
    # If the user's input cannot be converted to an integer, set a default value.
    print("Invalid input for repetitions. Using 5 as default.")
    num_repetitions = 5

# --- Further Input Validation ---
# Ensure the number of repetitions is within a reasonable range (1 to 15).
# This prevents excessively long outputs or empty patterns.
if num_repetitions < 1:
    num_repetitions = 1
elif num_repetitions > 15:
    num_repetitions = 15
    print("Limiting repetitions to 15 for a concise output.")
# --- End of Further Input Validation ---

# Print a header to indicate the start of the pattern.
print("\n--- Here is your custom pattern ---")

# Use a for loop to repeat the pattern.
# The `_` is used as a variable name when we don't care about the loop counter itself,
# just that the loop runs a certain number of times.
for _ in range(num_repetitions):
    # Print the chosen character followed by a space,
    # and then print the character multiplied by 3, followed by another space,
    # and finally the character again.
    # String multiplication (pattern_char * 3) repeats the character.
    # The 'f-string' (f"...") allows us to easily embed variables into strings.
    print(f"{pattern_char} {pattern_char * 3} {pattern_char}")

# Print a footer for better readability.
print("--- Pattern generation complete ---\n")
```
