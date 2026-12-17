class Task:
    def __init__(self, task_id, pickup, destination, priority=1):
        self.task_id = task_id
        self.pickup = pickup
        self.destination = destination
        self.priority = priority
        self.status = "Pending"
        self.assigned_robot = None

    def display_task(self):
        print(f"\nTask ID: {self.task_id}")
        print(f"Pickup: {self.pickup}")
        print(f"Destination: {self.destination}")
        print(f"Priority: {self.priority}")
        print(f"Status: {self.status}")
        print(f"Assigned Robot: {self.assigned_robot}")


class TaskManager:
    def __init__(self):
        self.tasks = []

    def create_task(self, pickup, destination, priority=1):
        task_id = len(self.tasks) + 1

        task = Task(task_id, pickup, destination, priority)
        self.tasks.append(task)

        print(f"Task {task_id} created successfully!")

    def show_pending_tasks(self):
        pending = [
            task for task in self.tasks
            if task.status == "Pending"
        ]

        pending.sort(key=lambda task: task.priority, reverse=True)

        if not pending:
            print("No pending tasks.")
            return

        print("\n--- PENDING TASKS ---")

        for task in pending:
            task.display_task()

    def assign_task(self, task_id, robot_id):
        for task in self.tasks:
            if task.task_id == task_id and task.status == "Pending":
                task.assigned_robot = robot_id
                task.status = "Assigned"
                print(f"Task {task_id} assigned to {robot_id}.")
                return

        print("Task not found or already assigned.")

    def complete_task(self, task_id):
        for task in self.tasks:
            if task.task_id == task_id and task.status == "Assigned":
                task.status = "Completed"
                print(f"Task {task_id} completed!")
                return

        print("Task cannot be completed.")


if __name__ == "__main__":
    manager = TaskManager()

    manager.create_task((0, 9), (9, 9), 2)
    manager.create_task((1, 1), (0, 0), 3)

    manager.show_pending_tasks()

    manager.assign_task(1, "Robot-01")
    manager.complete_task(1)

    manager.show_pending_tasks()
