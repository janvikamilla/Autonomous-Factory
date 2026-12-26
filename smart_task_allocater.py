
from collections import deque


class SmartTaskAllocator:

    def __init__(self, obstacles=None, rows=10, cols=10):
        self.rows = rows
        self.cols = cols
        self.obstacles = set(obstacles or [])

        self.robots = {}
        self.tasks = []
        self.assignments = {}

    def add_robot(self, robot_id, position):
        if robot_id in self.robots:
            return False

        if not self.is_valid(position):
            return False

        if position in self.obstacles:
            return False

        if position in self.robot_positions():
            return False

        self.robots[robot_id] = {
            "position": position,
            "status": "Available"
        }
        return True

    def add_task(self, task_id, destination):
        if not self.is_valid(destination):
            return False

        if destination in self.obstacles:
            return False

        if any(task["id"] == task_id for task in self.tasks):
            return False

        self.tasks.append({
            "id": task_id,
            "destination": destination,
            "status": "Pending",
            "assigned_robot": None
        })
        return True

    def is_valid(self, position):
        row, col = position

        return (
            0 <= row < self.rows
            and 0 <= col < self.cols
        )

    def robot_positions(self):
        return {
            robot["position"]
            for robot in self.robots.values()
        }

    def find_distance(self, start, goal):
        queue = deque([(start, 0)])
        visited = {start}

        directions = [
            (0, 1), (0, -1),
            (1, 0), (-1, 0)
        ]

        while queue:
            current, distance = queue.popleft()

            if current == goal:
                return distance

            for dr, dc in directions:
                next_position = (
                    current[0] + dr,
                    current[1] + dc
                )

                if not self.is_valid(next_position):
                    continue

                if next_position in self.obstacles:
                    continue

                if next_position not in visited:
                    visited.add(next_position)
                    queue.append(
                        (next_position, distance + 1)
                    )

        return None

    def assign_tasks(self):

        for task in self.tasks:

            if task["status"] != "Pending":
                continue

            best_robot = None
            shortest_distance = float("inf")

            for robot_id, robot in self.robots.items():

                if robot["status"] != "Available":
                    continue

                distance = self.find_distance(
                    robot["position"],
                    task["destination"]
                )

                if distance is not None and distance < shortest_distance:
                    shortest_distance = distance
                    best_robot = robot_id

            if best_robot is None:
                print("No available robot for task:", task["id"])
                continue

            task["assigned_robot"] = best_robot
            task["status"] = "Assigned"

            self.robots[best_robot]["status"] = "Busy"

            self.assignments[task["id"]] = best_robot

            print(
                f"Task {task['id']} assigned to {best_robot} "
                f"(distance: {shortest_distance})"
            )

    def complete_task(self, task_id):

        for task in self.tasks:

            if task["id"] == task_id and task["status"] == "Assigned":

                robot_id = task["assigned_robot"]

                task["status"] = "Completed"
                self.robots[robot_id]["status"] = "Available"

                print(f"Task {task_id} completed by {robot_id}.")
                return True

        return False

    def show_report(self):

        print("\n===== SMART TASK ALLOCATION REPORT =====")

        for task in self.tasks:
            print(
                task["id"],
                "|",
                task["status"],
                "| Robot:",
                task["assigned_robot"]
            )

        print("\nRobot Status:")

        for robot_id, robot in self.robots.items():
            print(robot_id, ":", robot["status"])


if __name__ == "__main__":

    allocator = SmartTaskAllocator()

    allocator.add_robot("R1", (1, 1))
    allocator.add_robot("R2", (8, 8))
    allocator.add_robot("R3", (1, 8))

    allocator.add_task("T1", (2, 2))
    allocator.add_task("T2", (8, 9))
    allocator.add_task("T3", (0, 9))

    allocator.assign_tasks()
    allocator.show_report()

    allocator.complete_task("T1")
    allocator.show_report()
    
