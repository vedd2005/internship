#Q20. Write a program to find the second largest element in a list.
list = [1, 2, 3, 4, 5]
if len(list) < 2:
    print("List does not have enough elements.")
else:
    largest = list[0]
    second_largest = list[0]
    for i in list:
        if i > largest:
            second_largest = largest
            largest = i
        elif i > second_largest and i != largest:
            second_largest = i
    print("The second largest element in the list is:", second_largest)