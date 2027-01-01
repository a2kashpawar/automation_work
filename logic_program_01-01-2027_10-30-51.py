```python
# A simple mood-reading chatbot for beginners!
import time

print("Hello! I am your personal mood reader.")
name = input("What is your name? ")

# Get the user's current feeling
mood = input(f"Nice to meet you, {name}. How are you feeling today? ").lower()

print("Analyzing your brainwaves...")
time.sleep(1.5)  # Creates a fun suspenseful pause

# React based on what they typed
if "happy" in mood or "great" in mood or "good" in mood:
    print(f"That's awesome, {name}! Keep smiling and spread the joy! 😊")
elif "sad" in mood or "tired" in mood or "bad" in mood:
    print(f"I'm sorry to hear that, {name}. Remember, tough times don't last, but tough people do. 🌟")
else:
    print(f"How mysterious, {name}! Every day is a new adventure. Have a wonderful day ahead! 🚀")
```
