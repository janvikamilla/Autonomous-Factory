
from order_manager import OrderManager
from production_line_manager import ProductionLineManager


class ProductionPlanner:
    def __init__(self, orders, production):
        self.orders = orders
        self.production = production
        self.active_jobs = {}

    def schedule_order(self, order_id):
        order = None

        for item in self.orders.orders:
            if item.order_id == order_id:
                order = item
                break

        if order is None:
            print("Order not found!")
            return False

        if order.status != "Pending":
            print("Order is not pending!")
            return False

        for station_id, station in self.production.stations.items():
            if station.status == "Idle":
                job_id = f"ORDER-{order_id}"

                success = self.production.assign_job(
                    station_id, job_id
                )

                if success:
                    self.active_jobs[order_id] = station_id
                    self.orders.update_status(
                        order_id, "Processing"
                    )

                    print(
                        f"Order {order_id} assigned to "
                        f"{station.station_name}."
                    )
                    return True

        print("No available production station!")
        return False

    def complete_production(self, order_id):
        if order_id not in self.active_jobs:
            print("No active production job found!")
            return False

        station_id = self.active_jobs[order_id]

        success = self.production.complete_job(station_id)

        if success:
            self.orders.update_status(order_id, "Ready")
            del self.active_jobs[order_id]

            print(
                f"Order {order_id} is ready for dispatch!"
            )

            return True

        return False

    def show_active_jobs(self):
        print("\n===== ACTIVE PRODUCTION JOBS =====")

        if not self.active_jobs:
            print("No active production jobs.")
            return

        for order_id, station_id in self.active_jobs.items():
            print(f"Order {order_id}: Station {station_id}")


if __name__ == "__main__":
    orders = OrderManager()
    production = ProductionLineManager()

    production.add_station("S01", "Assembly Station")
    production.add_station("S02", "Packaging Station")

    order1 = orders.create_order(
        "Customer A", "Robot Parts", 20
    )

    order2 = orders.create_order(
        "Customer B", "Metal Components", 30
    )

    planner = ProductionPlanner(orders, production)

    planner.schedule_order(order1)
    planner.schedule_order(order2)

    planner.show_active_jobs()

    planner.complete_production(order1)

    orders.show_orders()
    production.show_production_report()
  
