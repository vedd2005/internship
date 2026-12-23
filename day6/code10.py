#list to be used in the question
#numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
#Q10.
#Given a list of prices, use map() to apply a 10% discount to each price.

prices = [100, 200, 300, 400, 500]
discounted_prices = list(map(lambda p: p * 0.9, prices))
print(discounted_prices)