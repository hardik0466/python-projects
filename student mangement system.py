# -*- coding: utf-8 -*-
"""
Created on Wed Apr 22 12:27:02 2026

@author: ASUS
"""

import json

FILE = "students.json"

# Load data
def load_data():
    try:
        with open(FILE, "r") as f:
            return json.load(f)
    except:
        return []

# Save data
def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

# Add student
def add_student(data):
    roll = input("Enter Roll No: ")
    name = input("Enter Name: ")
    marks = input("Enter Marks: ")

    data.append({"roll": roll, "name": name, "marks": marks})
    save_data(data)
    print("Student added!")

# View students
def view_students(data):
    if not data:
        print("No records found!")
    for s in data:
        print(s["roll"], s["name"], s["marks"])

# Search student
def search_student(data):
    roll = input("Enter Roll No to search: ")
    for s in data:
        if s["roll"] == roll:
            print("Found:", s)
            return
    print("Student not found!")

# Update student
def update_student(data):
    roll = input("Enter Roll No to update: ")
    for s in data:
        if s["roll"] == roll:
            s["name"] = input("New Name: ")
            s["marks"] = input("New Marks: ")
            save_data(data)
            print("Updated!")
            return
    print("Student not found!")

# Delete student
def delete_student(data):
    roll = input("Enter Roll No to delete: ")
    for s in data:
        if s["roll"] == roll:
            data.remove(s)
            save_data(data)
            print("Deleted!")
            return
    print("Student not found!")

# Main menu
def main():
    data = load_data()

    while True:
        print("\n1. Add\n2. View\n3. Search\n4. Update\n5. Delete\n6. Exit")
        ch = input("Enter choice: ")

        if ch == "1":
            add_student(data)
        elif ch == "2":
            view_students(data)
        elif ch == "3":
            search_student(data)
        elif ch == "4":
            update_student(data)
        elif ch == "5":
            delete_student(data)
        elif ch == "6":
            break
        else:
            print("Invalid choice!")

main()