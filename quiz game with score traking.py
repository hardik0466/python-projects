# -*- coding: utf-8 -*-
"""
Created on Wed Apr 22 12:26:27 2026

@author: ASUS
"""

# Quiz Game

questions = [
    {"q": "Capital of India?", "a": "Delhi"},
    {"q": "5 + 3 = ?", "a": "8"},
    {"q": "Python is a ___ language?", "a": "programming"}
]

score = 0

for q in questions:
    ans = input(q["q"] + " ")
    if ans.lower() == q["a"].lower():
        print("Correct!")
        score += 1
    else:
        print("Wrong!")

print("Your Score:", score)

# Save high score
try:
    with open("highscore.txt", "r") as f:
        high = int(f.read())
except:
    high = 0

if score > high:
    with open("highscore.txt", "w") as f:
        f.write(str(score))
    print("New High Score!")
else:
    print("High Score:", high)