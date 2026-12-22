
class WarehouseManager:
    def __init__(self):
        self.inventory = {}
        self.transaction_history = []

    def add_product(self, product, quantity):
        if quantity <= 0:
            print("Invalid quantity!")
            return False

        self.inventory[product] = (
            self.inventory.get(product, 0) + quantity
        )

        self.transaction_history.append(
            f"Added {quantity} units of {product}"
        )

        print(f"{quantity} units of {product} added.")
        return True

    def remove_product(self, product, quantity):
        if quantity <= 0:
            print("Invalid quantity!")
            return False

        available = self.inventory.get(product, 0)

        if available < quantity:
            print("Insufficient warehouse stock!")
            return False

        self.inventory[product] -= quantity

        self.transaction_history.append(
            f"Removed {quantity} units of {product}"
        )

        print(f"{quantity} units of {product} dispatched.")
        return True

    def check_stock(self, product):
        return self.inventory.get(product, 0)

    def show_inventory(self):
        print("\n===== WAREHOUSE INVENTORY =====")

        if not self.inventory:
            print("Warehouse is empty.")
            return

        for product, quantity in self.inventory.items():
            print(f"{product}: {quantity} units")

    def show_history(self):
        print("\n===== TRANSACTION HISTORY =====")

        for transaction in self.transaction_history:
            print(transaction)


if __name__ == "__main__":
    warehouse = WarehouseManager()

    warehouse.add_product("Robot Parts", 100)
    warehouse.add_product("Metal Components", 50)

    warehouse.remove_product("Robot Parts", 20)

    warehouse.show_inventory()
    warehouse.show_history()
  
