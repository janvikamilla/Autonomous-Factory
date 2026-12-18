
class RobotMonitor:
    def __init__(self):
        self.robots = {}

    def register_robot(self, robot_id, position=(0, 0), battery=100):
        self.robots[robot_id] = {
            "position": position,
            "battery": battery,
            "status": "Idle"
        }
        print(f"{robot_id} registered successfully.")

    def update_position(self, robot_id, position):
        if robot_id in self.robots:
            self.robots[robot_id]["position"] = position

    def update_battery(self, robot_id, battery):
        if robot_id in self.robots:
            self.robots[robot_id]["battery"] = max(
                0, min(100, battery)
            )

    def update_status(self, robot_id, status):
        if robot_id in self.robots:
            self.robots[robot_id]["status"] = status

    def show_robot_status(self):
        print("\n===== ROBOT MONITOR =====")

        for robot_id, data in self.robots.items():
            print(f"\nRobot: {robot_id}")
            print(f"Position: {data['position']}")
            print(f"Battery: {data['battery']}%")
            print(f"Status: {data['status']}")

    def get_low_battery_robots(self, threshold=20):
        return [
            robot_id
            for robot_id, data in self.robots.items()
            if data["battery"] <= threshold
        ]


if __name__ == "__main__":
    monitor = RobotMonitor()

    monitor.register_robot("Robot-01", (1, 1), 90)
    monitor.register_robot("Robot-02", (1, 8), 15)
    monitor.register_robot("Robot-03", (8, 1), 75)

    monitor.update_status("Robot-01", "Working")
    monitor.show_robot_status()

    print("\nLow Battery Robots:")
    print(monitor.get_low_battery_robots())
  
