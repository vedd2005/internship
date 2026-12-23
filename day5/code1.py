#1. Student Information
#• Create a dictionary containing a student's name, age, roll
#number, and marks.
#• Display all the details.
#• Update the student's marks.
#• Add a new key called grade.

dict_student = {
    "name" : "Vedant",
    "age" : 21,
    "roll_number" : 100784,
    "marks" : 90
}
print("Student Details:")
for key , value in dict_student.items():
    print(f"{key}: {value}")

dict_student["marks"] = 100
dict_student["grade"] = "A"

print("\nUpdated Student Details:")
for key , value in dict_student.items():
    print(f"{key}: {value}")