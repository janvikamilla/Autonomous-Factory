
class Order:
    def __init__(self, order_id, customer, product, quantity):
        self.order_id = order_id
        self.customer = customer
        self.product = product
        self.quantity = quantity
        self.status = "Pending"

    def display(self):
        print(f"\nOrder ID: {self.order_id}")
        print(f"Customer: {self.customer}")
        print(f"Product: {self.product}")
        print(f"Quantity: {self.quantity}")
        print(f"Status: {self.status}")


class OrderManager:
    def __init__(self):
        self.orders = []
        self.next_order_id = 1

    def create_order(self, customer, product, quantity):
        if quantity <= 0:
            print("Invalid order quantity!")
            return None

        order = Order(
            self.next_order_id,
            customer,
            product,
            quantity
        )

        self.orders.append(order)
        self.next_order_id += 1

        print(f"Order {order.order_id} created successfully!")
        return order.order_id

    def update_status(self, order_id, status):
        allowed_statuses = [
            "Pending",
            "Processing",
            "Ready",
            "Dispatched",
            "Cancelled"
        ]

        if status not in allowed_statuses:
            print("Invalid order status!")
            return False

        for order in self.orders:
            if order.order_id == order_id:
                order.status = status
                print(f"Order {order_id} updated to {status}.")
                return True

        print("Order not found!")
        return False

    def dispatch_order(self, order_id):
        for order in self.orders:
            if order.order_id == order_id:
                if order.status != "Ready":
                    print("Order must be Ready before dispatch!")
                    return False

                order.status = "Dispatched"
                print(f"Order {order_id} dispatched successfully!")
                return True

        print("Order not found!")
        return False

    def show_orders(self):
        print("\n===== CUSTOMER ORDER REPORT =====")

        if not self.orders:
            print("No orders available.")
            return

        for order in self.orders:
            order.display()


if __name__ == "__main__":
    manager = OrderManager()

    order1 = manager.create_order(
        "Customer A", "Robot Parts", 20
    )

    order2 = manager.create_order(
        "Customer B", "Metal Components", 50
    )

    manager.update_status(order1, "Processing")
    manager.update_status(order1, "Ready")
    manager.dispatch_order(order1)

    manager.show_orders()
  
