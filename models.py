'''
The four classes designed for the ByteBites app are:

Customer: Stores customer name and purchase history (list of transactions) to verify users and track past orders.
Item: Represents individual food items with attributes for name, price, category, and popularity rating.
ItemCatalog: Manages the full collection of items (as a list) and provides filtering by category (e.g., "Drinks" or "Desserts").
Transaction: Groups selected items into a single order, stores the item list, and computes the total cost via a method.
'''
from typing import List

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

class Item:
    def __init__(self, name, price, category, popularityRating):
        if price <= 0:
            raise ValueError("Price must be positive")
        if not (1 <= popularityRating <= 5):
            raise ValueError("Popularity rating must be between 1 and 5")
        self.name = name
        self.price = price
        self.category = category
        self.popularityRating = popularityRating

    def __str__(self):
        return f"{self.name} ({self.category}): ${self.price:.2f}, Rating: {self.popularityRating}"

class ItemCatalog:
    def __init__(self, items=None):
        self.items = items or []

    def add_item(self, item):
        if item not in self.items:
            self.items.append(item)

    def remove_item(self, item):
        if item in self.items:
            self.items.remove(item)

    def filter_by_category(self, category):
        return [item for item in self.items if item.category == category]

    def get_all_items(self):
        return self.items.copy()
    
    def filter_by_price_range(self, min_price: float, max_price: float) -> List[Item]:
        """
        Filters items by price range (inclusive).
        
        Args:
            min_price (float): Minimum price threshold.
            max_price (float): Maximum price threshold.
        
        Returns:
            List[Item]: Items within the price range.
        """
        return [item for item in self.items if min_price <= item.price <= max_price]
    
    def filter_by_popularity(self, min_rating: int) -> List[Item]:
        """
        Filters items by minimum popularity rating.
        
        Args:
            min_rating (int): Minimum rating (1-5).
        
        Returns:
            List[Item]: Items with rating >= min_rating.
        """
        return [item for item in self.items if item.popularityRating >= min_rating]
    
    def filter_by_name(self, keyword: str) -> List[Item]:
        """
        Filters items by name containing the keyword (case-insensitive).
        
        Args:
            keyword (str): Search keyword.
        
        Returns:
            List[Item]: Items whose name contains the keyword.
        """
        keyword_lower = keyword.lower()
        return [item for item in self.items if keyword_lower in item.name.lower()]
    
    def sort_by_price(self, ascending: bool = True) -> List[Item]:
        """
        Sorts items by price.
        
        Args:
            ascending (bool): True for ascending, False for descending.
        
        Returns:
            List[Item]: Sorted list of items.
        """
        return sorted(self.items, key=lambda item: item.price, reverse=not ascending)
    
    def sort_by_popularity(self, ascending: bool = False) -> List[Item]:
        """
        Sorts items by popularity rating.
        
        Args:
            ascending (bool): True for ascending, False for descending (default highest first).
        
        Returns:
            List[Item]: Sorted list of items.
        """
        return sorted(self.items, key=lambda item: item.popularityRating, reverse=not ascending)
    
    def sort_by_name(self, ascending: bool = True) -> List[Item]:
        """
        Sorts items alphabetically by name.
        
        Args:
            ascending (bool): True for ascending, False for descending.
        
        Returns:
            List[Item]: Sorted list of items.
        """
        return sorted(self.items, key=lambda item: item.name, reverse=not ascending)
    
    def sort_by_category(self, ascending: bool = True) -> List[Item]:
        """
        Sorts items by category, then by name.
        
        Args:
            ascending (bool): True for ascending, False for descending.
        
        Returns:
            List[Item]: Sorted list of items.
        """
        return sorted(self.items, key=lambda item: (item.category, item.name), reverse=not ascending)

class Transaction:
    def __init__(self, items=None):
        self.items = items or []

    def add_item(self, item):
        self.items.append(item)

    def remove_item(self, item):
        if item in self.items:
            self.items.remove(item)

    def compute_total_cost(self):
        return sum(item.price for item in self.items)
    
    def compute_subtotal(self) -> float:
        """
        Computes the subtotal (same as total cost for now).
        
        Returns:
            float: Subtotal amount.
        """
        return self.compute_total_cost()
    
    def get_item_count(self) -> int:
        """
        Gets the number of items in the transaction.
        
        Returns:
            int: Item count.
        """
        return len(self.items)
    
    def apply_discount(self, discount_percent: float) -> float:
        """
        Applies a percentage discount to the total cost.
        
        Args:
            discount_percent (float): Discount percentage (e.g., 10.0 for 10%).
        
        Returns:
            float: Discounted total cost.
        """
        total = self.compute_total_cost()
        discount = total * (discount_percent / 100)
        return total - discount