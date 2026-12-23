#list to be used in the question
#numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
#Q19.
#From a list of strings, use filter() to select strings longer than 3 characters, then use map() to convert
#them to uppercase.
strings = ["apple", "kiwi", "banana", "grape", "pear"]
filtered_strings = list(filter(lambda s: len(s) > 3, strings))
uppercase_strings = list(map(lambda s: s.upper(), filtered_strings))
print(uppercase_strings)
