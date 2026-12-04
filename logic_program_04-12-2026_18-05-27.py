```python
# A tiny mood-reading script for Python beginners!
# Type in your current energy level and see what happens.

print("--- Welcome to the Digital Fortune Teller ---")

# Ask the user for input
energy = input("How are you feeling right now? (tired, excited, bored): ").lower()

# Check the input and give a unique response
if energy == "tired":
    print("Zzz... Python suggests a 10-minute nap and a glass of water!")
elif energy == "excited":
    print("Awesome! Channel that energy into writing some code!")
elif energy == "bored":
    print("Time to build a robot. Or at least learn a new print statement.")
else:
    print(f"Ah, '{energy}' is a mystery to me, but I hope you have a great day!")

print("--- Thanks for playing! ---")
```
