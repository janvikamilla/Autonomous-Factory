
import unittest
from contextlib import redirect_stdout
from io import StringIO

from factory_workflow import FactoryWorkflow


class TestFactoryWorkflow(unittest.TestCase):

    def setUp(self):
        self.factory = FactoryWorkflow()

    def run_silently(self, function, *args):
        with redirect_stdout(StringIO()):
            return function(*args)

    def test_successful_order_workflow(self):
        result = self.run_silently(
            self.factory.process_order,
            "Customer A",
            "Robot Parts",
            20
        )

        self.assertTrue(result)

        order = self.factory.orders.orders[0]

        self.assertEqual(order.status, "Dispatched")
        self.assertEqual(
            self.factory.warehouse.check_stock("Robot Parts"),
            0
        )

    def test_invalid_order_quantity(self):
        result = self.run_silently(
            self.factory.process_order,
            "Customer B",
            "Robot Parts",
            0
        )

        self.assertFalse(result)
        self.assertEqual(len(self.factory.orders.orders), 0)

    def test_multiple_orders(self):
        first = self.run_silently(
            self.factory.process_order,
            "Customer A",
            "Steel Parts",
            10
        )

        second = self.run_silently(
            self.factory.process_order,
            "Customer B",
            "Plastic Parts",
            15
        )

        self.assertTrue(first)
        self.assertTrue(second)
        self.assertEqual(len(self.factory.orders.orders), 2)


if __name__ == "__main__":
    unittest.main()
    
