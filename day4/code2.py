#Q.2Write a program to find the length of a list without using len().
list = [1,2,3,4,5]
count = 0
for i in list:
    count += 1
print("Length of the list is:", count)