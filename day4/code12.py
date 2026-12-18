#Q12. Write a program to create a new list containing only numbers greater than 10.
list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
new_list = []
for i in list:
    if i > 10:
        new_list.append(i)
print("New list containing only numbers greater than 10 is:", new_list)
