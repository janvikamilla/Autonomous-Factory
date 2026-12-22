
from order_manager import OrderManager
from warehouse_manager import WarehouseManager


class DispatchManager:
    def __init__(self, order_manager, warehouse_manager):
        self.order_manager = order_manager
        self.warehouse_manager = warehouse_manager
        self.dispatch_history = []

    def dispatch_order(self, order_id):
        order = None

        for item in self.order_manager.orders:
            if item.order_id == order_id:
                order = item
                break

        if order is None:
            print("Order not found!")
            return False

        if order.status != "Ready":
            print("Order is not ready for dispatch!")
            return False

        available = self.warehouse_manager.check_stock(
            order.product
        )

        if available < order.quantity:
            print("Insufficient warehouse stock!")
            return False

        if not self.warehouse_manager.remove_product(
            order.product, order.quantity
        ):
            return False

        if not self.order_manager.dispatch_order(order_id):
            self.warehouse_manager.add_product(
                order.product, order.quantity
            )
            return False

        self.dispatch_history.append({
            "order_id": order_id,
            "customer": order.customer,
            "product": order.product,
            "quantity": order.quantity,
            "status": "Dispatched"
        })

        print(f"Order {order_id} successfully dispatched!")
        return True

    def show_dispatch_history(self):
        print("\n===== DISPATCH HISTORY =====")

        if not self.dispatch_history:
            print("No dispatch records.")
            return

        for record in self.dispatch_history:
            print(record)


if __name__ == "__main__":
    orders = OrderManager()
    warehouse = WarehouseManager()

    warehouse.add_product("Robot Parts", 100)

    order_id = orders.create_order(
        "Customer A", "Robot Parts", 20
    )

    orders.update_status(order_id, "Ready")

    dispatch = DispatchManager(orders, warehouse)

    dispatch.dispatch_order(order_id)

    warehouse.show_inventory()
    dispatch.show_dispatch_history()
  
