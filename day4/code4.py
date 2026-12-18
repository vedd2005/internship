#Q4. Write a program to find the largest element in a list without using max().
list = [1,2,3,4,5]
largest = list[0]   
for i in list:
    if i > largest:
        largest = i
print("Largest element in the list is:", largest)
