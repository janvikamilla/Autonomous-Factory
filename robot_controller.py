
# AUTONOMOUS FACTORY
# Robot Movement Controller

from factory_navigation import find_path


class RobotController:

    def __init__(self, robot_id, start_position):
        self.robot_id = robot_id
        self.position = start_position
        self.battery = 100
        self.status = "IDLE"
        self.movement_history = [start_position]

    def move_to(self, destination):

        route = find_path(self.position, destination)

        if not route:
            print("No valid route found!")
            return False

        self.status = "MOVING"

        print(f"\n{self.robot_id} started moving.")

        for next_position in route[1:]:

            if self.battery <= 0:
                self.status = "STOPPED"
                print("Battery exhausted!")
                return False

            self.position = next_position
            self.battery -= 1

            self.movement_history.append(next_position)

            print("Position:", self.position)
            print("Battery:", self.battery, "%")

        self.status = "IDLE"

        print(f"{self.robot_id} reached destination!")

        return True

    def show_status(self):

        print("\n===== ROBOT STATUS =====")
        print("Robot:", self.robot_id)
        print("Position:", self.position)
        print("Battery:", self.battery, "%")
        print("Status:", self.status)
        print("Total movements:", len(self.movement_history) - 1)


if __name__ == "__main__":

    robot = RobotController("ROBO-01", (1, 1))

    robot.move_to((9, 9))

    robot.show_status()
  
