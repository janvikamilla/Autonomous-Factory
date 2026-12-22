
class ProductionTracker:

    def __init__(self, production_target):
        self.production_target = production_target
        self.completed_units = 0
        self.rejected_units = 0

    def record_production(self, quantity):
        if quantity <= 0:
            print("Invalid production quantity.")
            return

        self.completed_units += quantity
        print(f"{quantity} units produced successfully.")

    def record_rejection(self, quantity):
        if quantity <= 0:
            print("Invalid rejection quantity.")
            return

        self.rejected_units += quantity
        print(f"{quantity} units rejected.")

    def remaining_units(self):
        return max(0, self.production_target - self.completed_units)

    def progress_percentage(self):
        if self.production_target <= 0:
            return 0

        return min(
            100,
            (self.completed_units / self.production_target) * 100
        )

    def production_efficiency(self):
        total = self.completed_units + self.rejected_units

        if total == 0:
            return 0

        return (self.completed_units / total) * 100

    def show_report(self):
        print("\n===== PRODUCTION TRACKER =====")
        print("Production Target:", self.production_target)
        print("Completed Units:", self.completed_units)
        print("Rejected Units:", self.rejected_units)
        print("Remaining Units:", self.remaining_units())
        print("Progress:", round(self.progress_percentage(), 2), "%")
        print("Efficiency:", round(self.production_efficiency(), 2), "%")


if __name__ == "__main__":
    tracker = ProductionTracker(100)

    tracker.record_production(30)
    tracker.record_production(25)
    tracker.record_rejection(5)

    tracker.show_report()
  
