```python
# A tiny text-based mood reader for beginners!
import time

print("🔮 Welcome to the Magic Mood Crystal! 🔮")
name = input("What is your name? ")

print("Concentrating...")
time.sleep(1.5)  # Adds a cool dramatic pause

# Let's count the letters in their name to determine their "vibe"
vibe_score = len(name) % 3

if vibe_score == 0:
    print(
        f"✨ {name}, your aura is radiant! You're ready to conquer the world today."
    )
elif vibe_score == 1:
    print(
        f"☕ {name}, your vibe is chill. Time to grab a warm drink and relax."
    )
else:
    print(
        f"🚀 {name}, you have chaotic good energy! Expect a fun surprise soon."
    )

print("Thanks for playing!")
```
