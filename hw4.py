products = [
    {"name": "Laptop", "price": 1200},
    {"name": "Mouse", "price": 15},
    {"name": "Keyboard", "price": 25},
    {"name": "Monitor", "price": 150},
    {"name": "Power", "price": 100},
    {"name": "Pad", "price": 10},
]

cheap_products = list(filter(lambda p: p["price"] < 100, products))
category = list(map(lambda d: (d["name"], d["price"]), products))
sort = sorted(products, key = lambda c: c["price"])
from functools import reduce
total = reduce(lambda acc, p: acc + p["price"], products, 0)
print(cheap_products)
print(category)
print(sort)
print(total)




