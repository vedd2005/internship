#Q7. Write a program to count how many odd numbers are present in a list.
list = [1,2,3,4,5,6,7,8,9,10]
count = 0
for i in list:
    if i % 2 != 0:
        count += 1
print("Number of odd numbers in the list is:", count)