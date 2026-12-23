#list to be used in the question
#numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
#Q16.
#Use filter() to remove empty strings from a list
strings = ["apple", "", "banana", "", "kiwi", "", "grape", "", "orange"]
filtered_strings = list(filter(lambda s: s != "", strings))
print(filtered_strings)