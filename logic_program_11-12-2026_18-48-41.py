```python
# A tiny mood-reading script for Python beginners!
# Type in your current energy level and see what happens.

print("--- Welcome to the Digital Fortune Cookie ---")
energy = input("How are you feeling right now? (tired, okay, hyper): ").lower()

if energy == "tired":
    print("🤖 Robot says: Go drink some water and take a 10-minute nap!")
elif energy == "hyper":
    print("🤖 Robot says: Channel that power! Write 50 lines of code right now!")
elif energy == "okay":
    print("🤖 Robot says: Consistency is key. You're doing great!")
else:
    print("🤖 Robot says: Mysterious mood! That means anything is possible today.")
```
