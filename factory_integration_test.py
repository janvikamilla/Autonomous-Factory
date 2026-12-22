
from order_manager import OrderManager
from production_line_manager import ProductionLineManager
from production_planner import ProductionPlanner
from warehouse_manager import WarehouseManager
from dispatch_manager import DispatchManager


def run_integration_test():
    print("\n===== FACTORY INTEGRATION TEST =====")

    # Initialize factory systems
    orders = OrderManager()
    production = ProductionLineManager()
    warehouse = WarehouseManager()

    # Register production station
    production.add_station("S01", "Assembly Station")

    # Create customer order
    order_id = orders.create_order(
        "Customer A",
        "Robot Parts",
        20
    )

    # Schedule production
    planner = ProductionPlanner(orders, production)

    assert planner.schedule_order(order_id)
    print("PASS: Production scheduling")

    # Complete production
    assert planner.complete_production(order_id)
    print("PASS: Production completion")

    # Add manufactured products to warehouse
    warehouse.add_product("Robot Parts", 20)

    # Dispatch customer order
    dispatcher = DispatchManager(orders, warehouse)

    assert dispatcher.dispatch_order(order_id)
    print("PASS: Order dispatch")

    # Verify final results
    order = orders.orders[0]

    assert order.status == "Dispatched"
    assert warehouse.check_stock("Robot Parts") == 0

    print("PASS: Final order status")
    print("PASS: Warehouse inventory updated")

    print("\n===== ALL TESTS PASSED =====")


if __name__ == "__main__":
    run_integration_test()
  
