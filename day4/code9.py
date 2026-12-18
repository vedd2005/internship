#Q9. Write a program to check whether a given number exists in a list.
list = [1,2,3,4,5]
number = 3
exists = False
for i in list:
    if i == number:
        exists = True
        break
if exists:
    print("Number exists in the list")
else:
    print("Number does not exist in the list")