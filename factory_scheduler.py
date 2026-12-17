from task_manager import TaskManager


class FactoryScheduler:
    def __init__(self, task_manager, robot_ids):
        self.task_manager = task_manager
        self.robot_ids = robot_ids
        self.busy_robots = []

    def get_available_robot(self):
        for robot_id in self.robot_ids:
            if robot_id not in self.busy_robots:
                return robot_id
        return None

    def schedule_tasks(self):
        pending_tasks = [
            task for task in self.task_manager.tasks
            if task.status == "Pending"
        ]

        pending_tasks.sort(
            key=lambda task: task.priority,
            reverse=True
        )

        for task in pending_tasks:
            robot = self.get_available_robot()

            if robot is None:
                print("No available robots!")
                break

            self.task_manager.assign_task(
                task.task_id, robot
            )
            self.busy_robots.append(robot)

    def release_robot(self, robot_id):
        if robot_id in self.busy_robots:
            self.busy_robots.remove(robot_id)
            print(f"{robot_id} is now available.")


if __name__ == "__main__":
    manager = TaskManager()

    manager.create_task((0, 9), (9, 9), 2)
    manager.create_task((1, 1), (0, 0), 3)
    manager.create_task((8, 1), (9, 9), 1)

    scheduler = FactoryScheduler(
        manager,
        ["Robot-01", "Robot-02", "Robot-03"]
    )

    scheduler.schedule_tasks()
