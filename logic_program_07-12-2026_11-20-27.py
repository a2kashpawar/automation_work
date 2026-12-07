```python
# A tiny ASCII Art Generator for beginners!
# This script turns your favorite word into a secret bouncing display.

# 1. Ask the user for a word
word = input("Enter a short word: ")

# 2. Get the length of the word to use in our math
length = len(word)

# 3. Use a loop to print the word with expanding spaces
print("\nBehold, your word in motion:\n")
for i in range(1, 6):
    # Multiply spaces by the loop number to create a shifting effect
    spaces = " " * (i * 2)
    print(spaces + word)

print("\n✨ Magic complete! ✨")
```
