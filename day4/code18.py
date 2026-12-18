#Q18. Write a program to remove duplicate elements from a list.
list = [1, 2, 3, 2, 4, 1, 5]
unique_list = []
for i in list:
    if i not in unique_list:
        unique_list.append(i)
print("List after removing duplicates is:", unique_list)