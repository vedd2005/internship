#Q4.
#Given a list of prices, use map() to increase each price by 10%.
prices = [100, 200, 300, 400]
increased_prices = list(map(lambda p: int(p * 1.10), prices))    
print(increased_prices)