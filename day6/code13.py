#list to be used in the question
#numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
#Q13.
#Use filter() to extract numbers greater than 50 from a list.
numbers = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
greater_than_50 = list(filter(lambda x: x > 50, numbers))
print(greater_than_50)