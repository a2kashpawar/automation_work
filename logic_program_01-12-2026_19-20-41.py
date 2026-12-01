```python
# Import the 'random' module to use its shuffling capabilities
import random

# Ask the user to enter a phrase or sentence
# This input will be processed to create a unique display
user_input = input("Enter a short phrase or sentence: ")

# Initialize an empty list to store our modified words
processed_words = []

# Split the user's input into individual words
# Iterate through each word to apply a transformation
for word in user_input.split():
    # If the word is too short to be interesting, keep it as is
    if len(word) <= 2:
        processed_words.append(word)
        continue # Move to the next word in the loop

    # For longer words, we'll try to "center-scramble" them
    # Keep the first and last characters in their original positions
    first_char = word[0]
    last_char = word[-1]

    # Extract the middle part of the word
    # Convert it to a list of characters so it can be shuffled
    middle_chars = list(word[1:-1])

    # Randomly shuffle the order of the middle characters
    random.shuffle(middle_chars)

    # Join the shuffled middle characters back into a string
    shuffled_middle = "".join(middle_chars)

    # Reconstruct the word with the original first, scrambled middle, and original last character
    modified_word = first_char + shuffled_middle + last_char

    # Add the newly modified word to our list
    processed_words.append(modified_word)

# Join all the processed words back together with spaces
# This forms our final, uniquely transformed output
final_output = " ".join(processed_words)

# Print the original input for comparison
print(f"\nYour original input: {user_input}")

# Print the uniquely transformed output
# Notice how the middle letters of most words are jumbled!
print(f"Here's your phrase 'jumbled': {final_output}")
```
