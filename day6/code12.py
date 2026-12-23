#list to be used in the question
#numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
#Q12.
#Use filter() to create a list of odd numbers from a given list.
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
odd_numbers = list(filter(lambda x: x % 2 != 0, numbers))   
print(odd_numbers)
