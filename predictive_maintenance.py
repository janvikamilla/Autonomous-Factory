
class PredictiveMaintenance:
    def __init__(self, maintenance_interval=100):
        self.maintenance_interval = maintenance_interval
        self.robots = {}

    def register_robot(self, robot_id):
        self.robots[robot_id] = {
            "operating_hours": 0,
            "last_maintenance": 0,
            "maintenance_count": 0
        }

        print(f"{robot_id} registered for maintenance monitoring.")

    def record_operating_hours(self, robot_id, hours):
        if robot_id not in self.robots:
            print("Robot not found!")
            return

        if hours <= 0:
            print("Invalid operating hours!")
            return

        self.robots[robot_id]["operating_hours"] += hours

        print(f"{robot_id}: {hours} operating hours recorded.")

    def check_maintenance(self, robot_id):
        if robot_id not in self.robots:
            print("Robot not found!")
            return

        robot = self.robots[robot_id]

        hours_since_service = (
            robot["operating_hours"] -
            robot["last_maintenance"]
        )

        if hours_since_service >= self.maintenance_interval:
            print(f"WARNING: {robot_id} needs maintenance!")
            return True

        remaining = self.maintenance_interval - hours_since_service

        print(f"{robot_id}: {remaining} hours until maintenance.")
        return False

    def complete_maintenance(self, robot_id):
        if robot_id not in self.robots:
            print("Robot not found!")
            return

        robot = self.robots[robot_id]

        robot["last_maintenance"] = robot["operating_hours"]
        robot["maintenance_count"] += 1

        print(f"Maintenance completed for {robot_id}.")

    def show_maintenance_report(self):
        print("\n===== MAINTENANCE REPORT =====")

        for robot_id, data in self.robots.items():
            print(f"\nRobot: {robot_id}")
            print("Operating Hours:", data["operating_hours"])
            print("Maintenance Count:", data["maintenance_count"])

            self.check_maintenance(robot_id)


if __name__ == "__main__":
    maintenance = PredictiveMaintenance(maintenance_interval=100)

    maintenance.register_robot("Robot-01")
    maintenance.register_robot("Robot-02")

    maintenance.record_operating_hours("Robot-01", 120)
    maintenance.record_operating_hours("Robot-02", 60)

    maintenance.check_maintenance("Robot-01")

    maintenance.complete_maintenance("Robot-01")

    maintenance.show_maintenance_report()
  
