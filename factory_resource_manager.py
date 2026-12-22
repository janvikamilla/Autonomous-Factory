
class FactoryResourceManager:

    def __init__(self):
        self.electricity_used = 0
        self.material_stock = {}
        self.machine_hours = {}

    def add_material(self, material, quantity):
        if quantity <= 0:
            return False

        self.material_stock[material] = (
            self.material_stock.get(material, 0) + quantity
        )
        return True

    def use_material(self, material, quantity):
        if quantity <= 0:
            return False

        available = self.material_stock.get(material, 0)

        if available < quantity:
            print("Insufficient material:", material)
            return False

        self.material_stock[material] -= quantity
        return True

    def record_electricity(self, units):
        if units > 0:
            self.electricity_used += units

    def record_machine_hours(self, machine, hours):
        if hours <= 0:
            return

        self.machine_hours[machine] = (
            self.machine_hours.get(machine, 0) + hours
        )

    def show_report(self):
        print("\n===== FACTORY RESOURCE REPORT =====")

        print("\nElectricity Used:", self.electricity_used, "kWh")

        print("\nMaterial Stock:")
        for material, quantity in self.material_stock.items():
            print(material, ":", quantity)

        print("\nMachine Operating Hours:")
        for machine, hours in self.machine_hours.items():
            print(machine, ":", hours)


if __name__ == "__main__":
    manager = FactoryResourceManager()

    manager.add_material("Steel", 100)
    manager.add_material("Plastic", 50)

    manager.use_material("Steel", 20)

    manager.record_electricity(150)
    manager.record_machine_hours("Assembly Machine", 5)

    manager.show_report()
  
