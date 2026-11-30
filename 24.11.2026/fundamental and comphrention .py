
# Function and comphrenton 
prices = [500, 1200, 800, 2500, 300]
# 1. Function with default argument
def apply_discount(price, discount=10):
    return price - (price * discount / 100)
print("Discount:", apply_discount(1000))
print("Discount:", apply_discount(1000, 25))
# 2. Function using *args
def total(*args):
    return sum(args)
print("Total:", total(5, 10, 15))
# 3. Function using **kwargs
def describe(**kwargs):
    for key, value in kwargs.items():
        print(key, ":", value)
print("\nDescription:")
describe(name="Laptop", price=50000, brand="Dell")
# 4. List comprehension - prices above 1000
above_1000 = [price for price in prices if price > 1000]
print("\nAbove 1000:", above_1000)
# 5. map() with lambda - Add 18% GST
with_gst = list(map(lambda price: round(price * 1.18, 2), prices))
print("With GST:", with_gst)
# 6. filter() - Prices below 1000
below_1000 = list(filter(lambda price: price < 1000, prices))
print("Below 1000:", below_1000)
# 7. Bonus: Sales loop using for loop
sales = [1000, 2000, 3000, 4000]
print("\nFor Loop:")
for sale in sales:
    print(sale)
# 8. Bonus: Sales loop using while loop
print("\nWhile Loop:")
i = 0
while i < len(sales):
    print(sales[i])
    i += 1