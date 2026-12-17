m1 = int(input("Enter the marks of subject 1: "))
m2 = int(input("Enter the marks of subject 2: "))
m3 = int(input("Enter the marks of subject 3: "))
marks = (m1 + m2 + m3) / 3
print("The average marks of the three subjects is:", marks)
if marks >= 90:
    print("Grade: A")
elif marks >= 80:
    print("Grade: B")
elif marks >= 70:
    print("Grade: C")
elif marks >= 60:
    print("Grade: D")
else:
    print("Grade: F")