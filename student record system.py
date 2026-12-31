import json
import os

FILE_NAME = "students.json"

def load_data():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as f:
            return json.load(f)
    return []

def save_data(data):
    with open(FILE_NAME, "w") as f:
        json.dump(data, f, indent=4)

def next_id(data):
    # Highest ID plus one, so an ID is never repeated after a delete
    return max((s["id"] for s in data), default=0) + 1

def read_number(prompt):
    value = input(prompt)
    if not value.isdigit():
        print("Please enter a number")
        return None
    return int(value)

def add_student():
    data = load_data()
    name = input("Enter name: ")
    age = input("Enter age: ")
    course = input("Enter course: ")

    if not age.isdigit():
        print("Age must be a number")
        return

    student = {
        "id": next_id(data),
        "name": name,
        "age": int(age),
        "course": course
    }
    data.append(student)
    save_data(data)
    print("Student added successfully")

def view_students():
    data = load_data()
    print("\nID | Name | Age | Course")
    print("-" * 30)
    for s in data:
        print(f"{s['id']} | {s['name']} | {s['age']} | {s['course']}")

def update_student():
    data = load_data()
    sid = read_number("Enter ID to update: ")
    if sid is None:
        return
    for s in data:
        if s["id"] == sid:
            name = input("New name: ")
            age = read_number("New age: ")
            if age is None:
                return
            s["name"] = name
            s["age"] = age
            s["course"] = input("New course: ")
            save_data(data)
            print("Student updated")
            return
    print("Student not found")

def delete_student():
    data = load_data()
    sid = read_number("Enter ID to delete: ")
    if sid is None:
        return
    remaining = [s for s in data if s["id"] != sid]
    if len(remaining) == len(data):
        print("Student not found")
        return
    save_data(remaining)
    print("Student deleted")

while True:
    print("\n1.Add 2.View 3.Update 4.Delete 5.Exit")
    choice = input("Choose: ")
    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        update_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        break
