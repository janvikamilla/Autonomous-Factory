
class ProductionPerformanceMonitor:

    def __init__(self):
        self.records = []

    def record_performance(
        self,
        station_id,
        planned_units,
        actual_units,
        planned_hours,
        actual_hours
    ):
        if min(
            planned_units,
            actual_units,
            planned_hours,
            actual_hours
        ) < 0:
            print("Values cannot be negative.")
            return False

        if planned_hours == 0:
            print("Planned hours must be greater than zero.")
            return False

        production_score = (
            min(actual_units / planned_units, 1) * 100
            if planned_units > 0 else 0
        )

        time_score = (
            min(planned_hours / actual_hours, 1) * 100
            if actual_hours > 0 else 100
        )

        performance = (production_score + time_score) / 2

        record = {
            "station": station_id,
            "planned_units": planned_units,
            "actual_units": actual_units,
            "planned_hours": planned_hours,
            "actual_hours": actual_hours,
            "delay_hours": max(0, actual_hours - planned_hours),
            "performance": round(performance, 2)
        }

        self.records.append(record)

        print("Performance recorded successfully.")
        return True

    def show_report(self):
        print("\n===== PRODUCTION PERFORMANCE =====")

        if not self.records:
            print("No performance records available.")
            return

        for record in self.records:
            print("\nStation:", record["station"])
            print("Planned Units:", record["planned_units"])
            print("Actual Units:", record["actual_units"])
            print("Delay:", record["delay_hours"], "hours")
            print("Performance:", record["performance"], "%")


if __name__ == "__main__":
    monitor = ProductionPerformanceMonitor()

    monitor.record_performance(
        "S01", 100, 90, 8, 9
    )

    monitor.record_performance(
        "S02", 80, 80, 6, 5
    )

    monitor.show_report()
    
