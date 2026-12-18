#Q5. Write a program to find the smallest element in a list without using min().
list = [1,2,3,4,5]
smallest = list[0]   
for i in list:
    if i < smallest:
        smallest = i
print("smallest element in the list is:", smallest)