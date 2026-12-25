#Q2.
#Given a list of integers, use map() to create a new list containing the cube of each number.
numbers = [1, 2, 3, 4, 5]
cubes = list(map(lambda x: x ** 3, numbers))
print(cubes)