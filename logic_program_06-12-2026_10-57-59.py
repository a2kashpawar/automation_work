```python
# A simple "Mood Pet" simulator for beginners.
# It uses variables, user input, conditionals, and emojis!

print("Welcome to your digital Mood Pet! 🐾")

# Get the pet's name from the user
pet_name = input("What would you like to name your pet? ")

print(f"\nSay hello to {pet_name}! Let's see how they are feeling today.")

# Ask the user what they want to do
print("\nWhat do you want to do?")
print("1. Feed them a snack 🍎")
print("2. Play a game 🎾")
print("3. Let them sleep 💤")

choice = input("Enter the number of your choice (1, 2, or 3): ")

# Respond based on the user's choice using conditional statements
if choice == "1":
    print(f"\n{pet_name} happily munches on the snack. Yum! 🍏🐶")
    print("Happiness level: Maximum! ✨")

elif choice == "2":
    print(f"\n{pet_name} chases the ball and does a happy spin! 🎾🎉")
    print("Energy level: High! ⚡")

elif choice == "3":
    print(f"\n{pet_name} curls up in a tiny ball and softly snores. Zzz... 💤")
    print("Energy level: Rested! 🌙")

else:
    print(f"\n{pet_name} tilts their head in confusion. (Please pick 1, 2, or 3 next time!) ❓")

print(f"\nThanks for playing with {pet_name}! Run the script again anytime.")
```
