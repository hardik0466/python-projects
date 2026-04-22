# -*- coding: utf-8 -*-
"""
Created on Wed Apr 22 12:24:40 2026

@author: ASUS
"""

# Library Management System

library = []

def add_book():
    name = input("Enter book name: ")
    library.append({"name": name, "issued": False})
    print("Book added successfully!")

def display_books():
    print("\nLibrary Books:")
    for i, book in enumerate(library):
        status = "Issued" if book["issued"] else "Available"
        print(f"{i+1}. {book['name']} - {status}")

def issue_book():
    display_books()
    choice = int(input("Enter book number to issue: ")) - 1
    if not library[choice]["issued"]:
        library[choice]["issued"] = True
        print("Book issued successfully!")
    else:
        print("Book already issued!")

def return_book():
    display_books()
    choice = int(input("Enter book number to return: ")) - 1
    if library[choice]["issued"]:
        library[choice]["issued"] = False
        print("Book returned successfully!")
    else:
        print("Book was not issued!")

while True:
    print("\n1. Add Book\n2. Display Books\n3. Issue Book\n4. Return Book\n5. Exit")
    ch = int(input("Enter choice: "))

    if ch == 1:
        add_book()
    elif ch == 2:
        display_books()
    elif ch == 3:
        issue_book()
    elif ch == 4:
        return_book()
    elif ch == 5:
        break
    else:
        print("Invalid choice!")