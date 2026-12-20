
from factory_navigation import find_path


class RobotSimulator:
    def __init__(self, robot_id, start_position, battery=100):
        self.robot_id = robot_id
        self.position = start_position
        self.battery = battery
        self.movement_history = [start_position]

    def move_to(self, destination):
        print(f"\n{self.robot_id} starting navigation...")
        print("Current Position:", self.position)
        print("Destination:", destination)

        path = find_path(self.position, destination)

        if not path:
            print("No safe route available!")
            return False

        print("\nRoute:", path)

        for next_position in path[1:]:
            if self.battery <= 0:
                print("Battery empty! Movement stopped.")
                return False

            self.position = next_position
            self.battery = max(0, self.battery - 2)

            self.movement_history.append(self.position)

            print(
                f"Moved to {self.position} | "
                f"Battery: {self.battery}%"
            )

        print("\nDestination reached!")
        return True

    def show_status(self):
        print("\n===== ROBOT SIMULATION STATUS =====")
        print("Robot:", self.robot_id)
        print("Position:", self.position)
        print("Battery:", self.battery, "%")
        print("Movement History:", self.movement_history)


if __name__ == "__main__":
    robot = RobotSimulator(
        "Robot-01",
        (1, 1),
        100
    )

    robot.move_to((9, 9))
    robot.show_status()
  
