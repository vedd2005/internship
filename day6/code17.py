#list to be used in the question
#numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
#Q17.
#Given a list of numbers, use filter() to keep only multiples of 5.
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
multiples_of_5 = list(filter(lambda x: x % 5 == 0, numbers))
print(multiples_of_5)
