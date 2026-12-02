```python
# A magical fortune cookie simulator for beginners!
import random

# A list of mysterious fortunes
fortunes = [
    "A bug in your code today is a feature tomorrow.",
    "You will soon discover the power of the print() statement.",
    "A semicolon will go missing when you least expect it.",
    "Your future is as bright as an un-dimmed LED.",
    "An infinite loop of happiness is heading your way.",
]

print("--- 🥠 WELCOME TO THE DIGITAL FORTUNE COOKIE 🥠 ---")
name = input("What is your developer name? ")

# Pick a random fortune from the list
my_fortune = random.choice(fortunes)

print("\nCracking open your cookie, " + name + "...")
print("✨ Your Fortune: " + my_fortune + " ✨")
print("--------------------------------------------------")
```
