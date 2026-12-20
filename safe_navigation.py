
from factory_navigation import find_path
from collision_avoidance import CollisionAvoidance


class SafeNavigation:
    def __init__(self):
        self.collision_system = CollisionAvoidance()

    def plan_route(self, robot_id, start, destination):
        print(f"\nPlanning route for {robot_id}...")

        path = find_path(start, destination)

        if not path:
            print("No route available!")
            return None

        if self.collision_system.reserve_route(robot_id, path):
            print("Safe route:", path)
            return path

        print("Route blocked by another robot!")
        return None

    def finish_mission(self, robot_id):
        self.collision_system.release_route(robot_id)

    def show_active_routes(self):
        self.collision_system.show_reservations()


if __name__ == "__main__":
    navigation = SafeNavigation()

    route_1 = navigation.plan_route(
        "Robot-01",
        (1, 1),
        (1, 5)
    )

    route_2 = navigation.plan_route(
        "Robot-02",
        (2, 1),
        (0, 2)
    )

    navigation.show_active_routes()

    navigation.finish_mission("Robot-01")

    navigation.show_active_routes()
  
