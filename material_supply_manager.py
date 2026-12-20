
class MaterialSupplyManager:
    def __init__(self):
        self.inventory = {
            "Steel": 100,
            "Plastic": 150,
            "Aluminium": 80,
            "Copper": 60
        }

        self.low_stock_limit = 20
        self.supply_history = []

    def show_inventory(self):
        print("\n===== MATERIAL INVENTORY =====")

        for material, quantity in self.inventory.items():
            print(f"{material}: {quantity} units")

    def check_stock(self, material):
        return self.inventory.get(material, 0)

    def request_material(self, material, quantity, station_id):
        if quantity <= 0:
            print("Invalid material quantity!")
            return False

        if material not in self.inventory:
            print("Material not available in inventory!")
            return False

        if self.inventory[material] < quantity:
            print("Insufficient material stock!")
            return False

        self.inventory[material] -= quantity

        record = {
            "material": material,
            "quantity": quantity,
            "station": station_id,
            "status": "Delivered"
        }

        self.supply_history.append(record)

        print(
            f"{quantity} units of {material} supplied "
            f"to {station_id}."
        )

        return True

    def check_low_stock(self):
        print("\n===== LOW STOCK ALERTS =====")

        found = False

        for material, quantity in self.inventory.items():
            if quantity <= self.low_stock_limit:
                print(f"WARNING: {material} stock is low!")
                found = True

        if not found:
            print("All material stocks are sufficient.")

    def restock_material(self, material, quantity):
        if quantity <= 0:
            print("Invalid restock quantity!")
            return

        if material not in self.inventory:
            self.inventory[material] = 0

        self.inventory[material] += quantity

        print(f"{material} restocked by {quantity} units.")

    def show_supply_history(self):
        print("\n===== SUPPLY HISTORY =====")

        for record in self.supply_history:
            print(record)


if __name__ == "__main__":
    supply = MaterialSupplyManager()

    supply.show_inventory()

    supply.request_material("Steel", 30, "S01")
    supply.request_material("Copper", 50, "S02")

    supply.check_low_stock()

    supply.restock_material("Copper", 40)

    supply.show_inventory()
    supply.show_supply_history()
  
