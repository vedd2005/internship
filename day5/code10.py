#10.Create a tuple of 15 numbers and display only the even
#numbers.

even_numbers = tuple(i for i in range(1, 16) if i % 2 == 0)
print("Tuple of even numbers from 1 to 15:", even_numbers)
