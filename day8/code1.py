#Q1.
#Given a list of integers, use map() to create a new list containing the square of each number.
numbers = [1, 2, 3, 4, 5]
squares = list(map(lambda x: x ** 2, numbers))
print(squares)