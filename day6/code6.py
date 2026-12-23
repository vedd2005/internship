#list to be used in the question
#numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
#Q6.
#Given two lists of numbers, use map() to create a new list containing the sum of corresponding elements.
list1 = [1, 2, 3, 4, 5]
list2 = [6, 7, 8, 9, 10]
summed_list = list(map(lambda x, y: x + y, list1, list2))
print(summed_list)
