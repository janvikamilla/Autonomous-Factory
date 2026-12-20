
from robot_simulator import RobotSimulator


class RobotFleetManager:
    def __init__(self):
        self.fleet = {}

    def add_robot(self, robot_id, start_position, battery=100):
        if robot_id in self.fleet:
            print("Robot already registered!")
            return

        self.fleet[robot_id] = RobotSimulator(
            robot_id,
            start_position,
            battery
        )

        print(f"{robot_id} added to fleet.")

    def start_mission(self, robot_id, destination):
        if robot_id not in self.fleet:
            print("Robot not found!")
            return

        robot = self.fleet[robot_id]

        if robot.battery <= 0:
            print("Robot battery is empty!")
            return

        robot.move_to(destination)

    def show_fleet_status(self):
        print("\n===== ROBOT FLEET STATUS =====")

        for robot_id, robot in self.fleet.items():
            print(f"\nRobot: {robot_id}")
            print("Position:", robot.position)
            print("Battery:", robot.battery, "%")

    def show_movement_histories(self):
        print("\n===== FLEET MOVEMENT HISTORIES =====")

        for robot in self.fleet.values():
            robot.show_status()


if __name__ == "__main__":
    fleet = RobotFleetManager()

    fleet.add_robot("Robot-01", (1, 1), 100)
    fleet.add_robot("Robot-02", (1, 8), 90)
    fleet.add_robot("Robot-03", (8, 1), 80)

    fleet.start_mission("Robot-01", (9, 9))
    fleet.start_mission("Robot-02", (0, 9))
    fleet.start_mission("Robot-03", (0, 0))

    fleet.show_fleet_status()
    fleet.show_movement_histories()
    
