```python
# A tiny mood-reading script for Python beginners!
# Type in your current energy level and see what magic snack appears.

print("--- The Magical Snack Oracle ---")

# Ask the user for a number between 1 and 3
energy = input("On a scale of 1 to 3, how tired are you? ")

# Decide the snack based on their input
if energy == "1":
    snack = "🍕 Pizza. You are ready to conquer the world!"
elif energy == "2":
    snack = "☕ Coffee and a cookie. A solid, reliable choice."
elif energy == "3":
    snack = "🛌 Go straight to sleep. Code can wait!"
else:
    snack = "🍫 Chocolate. Because that's not a valid number, rebel!"

# Reveal the prophecy
print("\nOracle says you need:")
print(snack)
```
