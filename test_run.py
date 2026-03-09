from models import Item, ItemCatalog, Transaction

burger = Item("Spicy Burger", 8.99, "Entree", 4.7)
soda = Item("Large Soda", 2.49, "Drinks", 4.2)

catalog = ItemCatalog([burger, soda])
print(catalog.filter_by_category("Drinks"))

t = Transaction([burger, soda])
print(t.compute_total_cost())
#got 11.48