# -*- coding: utf-8 -*-
"""
Created on Wed Apr 22 12:22:54 2026

@author: ASUS
"""

# Student Grade Calculator

n = int(input("Enter number of subjects: "))
total = 0

for i in range(n):
    marks = int(input(f"Enter marks for subject {i+1}: "))
    total += marks

percentage = total / n

print("Total Marks:", total)
print("Percentage:", percentage)

if percentage >= 90:
    print("Grade: A")
elif percentage >= 75:
    print("Grade: B")
elif percentage >= 50:
    print("Grade: C")
else:
    print("Grade: Fail")