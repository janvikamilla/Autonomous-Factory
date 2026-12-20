
class CollisionAvoidance:
    def __init__(self):
        self.reservations = {}

    def check_route(self, robot_id, path):
        for position in path[1:]:
            for other_robot, reserved_path in self.reservations.items():

                if other_robot == robot_id:
                    continue

                if position in reserved_path:
                    print(
                        f"Collision risk! {position} "
                        f"is reserved by {other_robot}."
                    )
                    return False

        return True

    def reserve_route(self, robot_id, path):
        if not self.check_route(robot_id, path):
            print("Route reservation rejected.")
            return False

        self.reservations[robot_id] = path[1:]

        print(f"Safe route reserved for {robot_id}.")
        return True

    def release_route(self, robot_id):
        if robot_id in self.reservations:
            del self.reservations[robot_id]
            print(f"Route released for {robot_id}.")

    def show_reservations(self):
        print("\n===== ROUTE RESERVATIONS =====")

        if not self.reservations:
            print("No active reservations.")
            return

        for robot_id, path in self.reservations.items():
            print(f"{robot_id}: {path}")


if __name__ == "__main__":
    system = CollisionAvoidance()

    route_1 = [
        (1, 1), (1, 2), (1, 3), (1, 4)
    ]

    route_2 = [
        (2, 1), (1, 2), (0, 2)
    ]

    system.reserve_route("Robot-01", route_1)
    system.reserve_route("Robot-02", route_2)

    system.show_reservations()

    system.release_route("Robot-01")
    
