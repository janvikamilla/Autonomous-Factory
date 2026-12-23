
from production_line_manager import ProductionLineManager
from warehouse_manager import WarehouseManager


class SmartProductionController:

    def __init__(self, production, warehouse):
        self.production = production
        self.warehouse = warehouse
        self.production_history = []

    def start_production(self, order_id, product, quantity, station_id):

        print("\n===== SMART PRODUCTION CHECK =====")

        # Check raw material availability
        if self.warehouse.check_stock(product) < quantity:
            print("Production blocked: Insufficient stock.")
            return False

        # Check production station
        station = self.production.stations.get(station_id)

        if station is None:
            print("Production blocked: Station not found.")
            return False

        if station.status != "Idle":
            print("Production blocked: Station is busy.")
            return False

        # Reserve material
        if not self.warehouse.remove_product(product, quantity):
            print("Production blocked: Material reservation failed.")
            return False

        # Start production
        job_id = f"SMART-{order_id}"

        if not self.production.assign_job(station_id, job_id):
            self.warehouse.add_product(product, quantity)
            print("Production blocked: Could not start job.")
            return False

        self.production_history.append({
            "order_id": order_id,
            "product": product,
            "quantity": quantity,
            "station": station_id,
            "status": "In Progress"
        })

        print("Production successfully started!")
        return True

    def show_history(self):
        print("\n===== SMART PRODUCTION HISTORY =====")

        for job in self.production_history:
            print(job)


if __name__ == "__main__":
    production = ProductionLineManager()
    warehouse = WarehouseManager()

    production.add_station("S01", "Assembly Station")
    warehouse.add_product("Steel", 100)

    controller = SmartProductionController(production, warehouse)

    controller.start_production(
        1, "Steel", 20, "S01"
    )

    controller.show_history()
    
