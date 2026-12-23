#3. Student Marks Management System
#• Store student names and their marks in a dictionary.
#• Add new students.
#• Search for a student.
#• Update marks.
#• Delete a student.
#• Display the topper.

dict_Student = {
    "abhi": 85,
    "Vedant": 90,
    "adi": 78
}

def add_student(name, marks):
    dict_Student[name] = marks
    print(f"Added student {name} with marks {marks}.")
    

def search_student(name):
    if name in dict_Student:
        print(f"Student {name} found with marks {dict_Student[name]}.")
    else:
        print(f"Student {name} not found.")

def update_marks(name, new_marks):
    if name in dict_Student:
        dict_Student[name] = new_marks
        print(f"Updated marks for student {name} to {new_marks}.")
    else:
        print(f"Student {name} not found.")

def delete_student(name):
    if name in dict_Student:
        del dict_Student[name]
        print(f"Deleted student {name}.")
    else:
        print(f"Student {name} not found.")

def display_topper():
    topper = max(dict_Student, key=dict_Student.get)
    print(f"The topper is {topper} with marks {dict_Student[topper]}.")

while True:
    print("\nStudent Marks Management System")
    print("1. Add Student")
    print("2. Search Student")
    print("3. Update Marks")
    print("4. Delete Student")
    print("5. Display Topper")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        name = input("Enter student name: ")
        marks = int(input("Enter student marks: "))
        add_student(name, marks)
    elif choice == '2':
        name = input("Enter student name to search: ")
        search_student(name)
    elif choice == '3':
        name = input("Enter student name to update marks: ")
        new_marks = int(input("Enter new marks: "))
        update_marks(name, new_marks)
    elif choice == '4':
        name = input("Enter student name to delete: ")
        delete_student(name)
    elif choice == '5':
        display_topper()
    elif choice == '6':
        break
    else:
        print("Invalid choice. Please try again.")

        
