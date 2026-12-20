
"""Shopping cart management module."""


class ShoppingCart:
    def __init__(self):
        self.items = []

    def add_item(self, item, quantity, price):
        """Add an item to the shopping cart."""
        self.items.append({
            "item": item,
            "quantity": quantity,
            "price": price
        })

    def calculate_total(self):
        return sum(
            entry["quantity"] * entry["price"]
            for entry in self.items
        )

    def clear_cart(self):
        self.items.clear()
        return True
