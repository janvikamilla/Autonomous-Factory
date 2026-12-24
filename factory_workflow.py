
from order_manager import OrderManager
from production_line_manager import ProductionLineManager
from production_planner import ProductionPlanner
from warehouse_manager import WarehouseManager
from quality_gate_manager import QualityGateManager
from dispatch_manager import DispatchManager


class FactoryWorkflow:

    def __init__(self):
        self.orders = OrderManager()
        self.production = ProductionLineManager()
        self.warehouse = WarehouseManager()
        self.planner = ProductionPlanner(
            self.orders, self.production
        )
        self.quality = QualityGateManager()
        self.dispatcher = DispatchManager(
            self.orders, self.warehouse
        )

        self.production.add_station("S01", "Assembly Station")

    def process_order(self, customer, product, quantity):

        print("\n===== FACTORY WORKFLOW STARTED =====")

        # Step 1: Create order
        order_id = self.orders.create_order(
            customer, product, quantity
        )

        if order_id is None:
            print("Order creation failed.")
            return False

        print("Step 1: Order received.")

        # Step 2: Schedule production
        if not self.planner.schedule_order(order_id):
            print("Production scheduling failed.")
            return False

        print("Step 2: Production scheduled.")

        # Step 3: Complete production
        if not self.planner.complete_production(order_id):
            print("Production completion failed.")
            return False

        print("Step 3: Production completed.")

        # Step 4: Store finished products
        self.warehouse.add_product(product, quantity)

        print("Step 4: Products added to warehouse.")

        # Step 5: Quality inspection
        result = self.quality.inspect_order(
            order_id, 100, 100
        )

        if not self.quality.can_dispatch(order_id):
            print("Workflow stopped: Quality inspection failed.")
            return False

        print("Step 5: Quality inspection passed.")

        # Step 6: Dispatch order
        if not self.dispatcher.dispatch_order(order_id):
            print("Dispatch failed.")
            return False

        print("Step 6: Order dispatched successfully.")

        print("\n===== FACTORY WORKFLOW COMPLETED =====")
        return True


if __name__ == "__main__":

    factory = FactoryWorkflow()

    factory.process_order(
        "Customer A",
        "Robot Parts",
        20
    )

    factory.orders.show_orders()
    factory.warehouse.show_inventory()
    
