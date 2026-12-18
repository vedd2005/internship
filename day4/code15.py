#Q15. Write a program to remove all occurrences of a given element from a list.
list = [1, 2, 3, 2, 4, 2, 5]
element = 2
while element in list:
    list.remove(element)
print("List after removing all occurrences of", element, "is:", list)