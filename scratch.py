from models import Customer, Item, ItemCatalog, Transaction

c = Customer("Alanor")
i1 = Item("Spicy Burger", 8.99, "Entree", 4.7)
i2 = Item("Large Soda", 2.49, "Drinks", 4.2)

t = Transaction([i1, i2])

print(c.name)
print(i1.name, i1.price)
print(t.items)