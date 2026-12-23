#list to be used in the question
#numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
#Q14.
#Given a list of strings, use filter() to keep only strings with length greater than 4.
strings = ["apple", "banana", "kiwi", "grape", "orange"]
filtered_strings = list(filter(lambda s: len(s) > 4, strings))
print(filtered_strings)
