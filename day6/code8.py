#list to be used in the question
#numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
#Q8.
#Use map() to add 5 to every element in a list.
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
new_numbers = list(map(lambda i: i + 5, numbers))
print(new_numbers)
