from src import models, main    
from datetime import date, datetime

inventory = main.Inventory(2)

prod1 = models.Product(1, "try", 234, 131)
inventory.add(prod1)

some_product = models.Product(231, "jf", 234, 2432)

external_products = inventory.products
external_products.clear()

print(len(inventory.products))

external_products[999] = some_product

print(inventory.products)

product = models.Product(101, "Laptop", 500, 10)
print(product.id)

# product.id = 202

inventory.add(product)
inventory.add(some_product)
expired_product = models.ProductWithExpiryDate(1221, "Expired is", 223, 1, date.today())
expired_product2 = models.ProductWithExpiryDate(122, "another one", 223, 10, date.today())

inventory.add(expired_product)
inventory.add(expired_product2)
for prod in inventory.get_expired_products():
    print(prod)
    
inv = main.Inventory(3)

print(inv)