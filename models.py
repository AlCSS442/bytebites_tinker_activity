'''
The four classes designed for the ByteBites app are:

Customer: Stores customer name and purchase history (list of transactions) to verify users and track past orders.
Item: Represents individual food items with attributes for name, price, category, and popularity rating.
ItemCatalog: Manages the full collection of items (as a list) and provides filtering by category (e.g., "Drinks" or "Desserts").
Transaction: Groups selected items into a single order, stores the item list, and computes the total cost via a method.
'''
class Customer:
    def __init__(self, name, purchase_history=None):
        self.name = name
        self.purchase_history = purchase_history or []

    def add_transaction(self, transaction):
        self.purchase_history.append(transaction)

    def browse_catalog(self, catalog, category=None):
        if category:
            return catalog.filter_by_category(category)
        return catalog.get_all_items()

    def get_purchase_history(self):
        return self.purchase_history.copy()