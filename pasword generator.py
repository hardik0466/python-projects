# -*- coding: utf-8 -*-
"""
Created on Wed Apr 22 12:23:23 2026

@author: ASUS
"""

import random
import string

length = int(input("Enter password length: "))

characters = string.ascii_letters + string.digits + string.punctuation

password = ""

for i in range(length):
    password += random.choice(characters)

print("Generated Password:", password)