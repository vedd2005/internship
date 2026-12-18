#Q8. Write a program to count positive and negative numbers in a list.
list = [1, -2, 3, -4, 5, -6, 7, -8, 9, -10]
positive_count = 0
negative_count = 0
for i in list:
    if i > 0:
        positive_count += 1
    elif i < 0:
        negative_count += 1
print("Number of positive numbers in the list is:", positive_count)
print("Number of negative numbers in the list is:", negative_count)