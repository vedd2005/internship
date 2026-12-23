#list to be used in the question
#numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
#Q9.
#Use map() to calculate the cube of each number in a list
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
cubed_numbers = list(map(lambda x: x**3, numbers))
print(cubed_numbers)