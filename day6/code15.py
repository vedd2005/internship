#list to be used in the question
#numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
#Q15.
#Use filter() to extract positive numbers from a list.
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
positive_numbers = list(filter(lambda x: x > 0, numbers))
print(positive_numbers)