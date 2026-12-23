#list to be used in the question
#numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
#Q20.
#Given a list of numbers, use filter() to select numbers greater than 10, then use map() to double them.
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
greater_than_10 = list(filter(lambda x: x > 10, numbers))
doubled_numbers = list(map(lambda x: x * 2, greater_than_10))
print(doubled_numbers)