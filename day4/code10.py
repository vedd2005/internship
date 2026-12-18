#Q10. Write a program to count the frequency of a given element in a list.
list = [1, 2, 3, 2, 4, 2, 5]
element = 2
frequency = 0
for i in list:
    if i == element:
        frequency += 1
print("Frequency of", element, "in the list is:", frequency)
