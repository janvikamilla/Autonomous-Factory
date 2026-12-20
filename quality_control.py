
class QualityControl:
    def __init__(self):
        self.inspection_records = []
        self.accepted = 0
        self.rejected = 0

    def inspect_product(self, product_id, measurement, expected):
        if expected <= 0:
            print("Invalid expected measurement!")
            return

        tolerance = expected * 0.05

        difference = abs(measurement - expected)

        if difference <= tolerance:
            status = "Accepted"
            self.accepted += 1
        else:
            status = "Rejected"
            self.rejected += 1

        record = {
            "product_id": product_id,
            "measurement": measurement,
            "expected": expected,
            "status": status
        }

        self.inspection_records.append(record)

        print(f"\nProduct: {product_id}")
        print(f"Measured: {measurement}")
        print(f"Expected: {expected}")
        print(f"Result: {status}")

        return status

    def show_quality_report(self):
        total = self.accepted + self.rejected

        print("\n===== QUALITY CONTROL REPORT =====")
        print("Total Inspected:", total)
        print("Accepted:", self.accepted)
        print("Rejected:", self.rejected)

        if total > 0:
            rate = (self.accepted / total) * 100
            print("Quality Acceptance Rate:", round(rate, 2), "%")

    def show_inspection_history(self):
        print("\n===== INSPECTION HISTORY =====")

        for record in self.inspection_records:
            print(record)


if __name__ == "__main__":
    qc = QualityControl()

    qc.inspect_product("P001", 10.2, 10)
    qc.inspect_product("P002", 12.0, 10)
    qc.inspect_product("P003", 9.8, 10)

    qc.show_quality_report()
    qc.show_inspection_history()
  
