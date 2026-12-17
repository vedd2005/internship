def student_result(names,marks):
    if marks >= 40:
        print(f"{names} has passed the exam with marks {marks}.")
    else:
        print(f"{names} has failed the exam with marks {marks}.")

student_name = input("Enter student name: ")
student_marks = int(input("Enter student marks: "))
student_result(student_name, student_marks)