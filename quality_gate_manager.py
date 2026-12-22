
from quality_control import QualityControl


class QualityGateManager:

    def __init__(self):
        self.quality_control = QualityControl()
        self.inspection_results = {}

    def inspect_order(self, order_id, measurement, expected):
        result = self.quality_control.inspect_product(
            order_id,
            measurement,
            expected
        )

        self.inspection_results[order_id] = result

        print(f"\nOrder {order_id} quality result: {result}")

        return result

    def can_dispatch(self, order_id):
        result = self.inspection_results.get(order_id)

        if result == "Accepted":
            print(f"Order {order_id} passed quality inspection.")
            return True

        print(f"Order {order_id} cannot be dispatched.")
        return False

    def show_quality_status(self):
        print("\n===== QUALITY GATE REPORT =====")

        if not self.inspection_results:
            print("No inspections recorded.")
            return

        for order_id, result in self.inspection_results.items():
            print(f"Order {order_id}: {result}")


if __name__ == "__main__":
    quality_gate = QualityGateManager()

    quality_gate.inspect_order(1, 100, 102)
    quality_gate.inspect_order(2, 80, 100)

    quality_gate.can_dispatch(1)
    quality_gate.can_dispatch(2)

    quality_gate.show_quality_status()
  
