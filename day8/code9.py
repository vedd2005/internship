#Q9.
#Given two lists of equal length, use map() to create a new list containing the product of corresponding
#elements.

list1 = [1, 2, 3, 4, 5]
list2 = [10, 20, 30, 40, 50]
products = list(map(lambda x, y: x * y, list1, list2))
print(products)
