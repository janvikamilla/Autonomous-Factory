
from task_manager import TaskManager
from factory_scheduler import FactoryScheduler
from robot_monitor import RobotMonitor
from factory_alerts import FactoryAlerts
from factory_analytics import FactoryAnalytics
from factory_logger import FactoryLogger


class FactoryOperations:
    def __init__(self):
        self.robots = [
            "Robot-01",
            "Robot-02",
            "Robot-03"
        ]

        self.tasks = TaskManager()
        self.scheduler = FactoryScheduler(
            self.tasks, self.robots
        )

        self.monitor = RobotMonitor()
        self.alerts = FactoryAlerts()
        self.analytics = FactoryAnalytics()
        self.logger = FactoryLogger()

        self.initialize_robots()

    def initialize_robots(self):
        positions = [(1, 1), (1, 8), (8, 1)]

        for robot, position in zip(
            self.robots, positions
        ):
            self.monitor.register_robot(
                robot, position, 100
            )

            self.logger.robot_activity(
                robot, "Registered in factory"
            )

    def create_task(self, pickup, destination, priority):
        self.tasks.create_task(
            pickup, destination, priority
        )

        self.analytics.add_task()

        self.logger.record_event(
            "New factory task created"
        )

    def assign_tasks(self):
        self.scheduler.schedule_tasks()

        for task in self.tasks.tasks:
            if task.status == "Assigned":
                self.monitor.update_status(
                    task.assigned_robot, "Working"
                )

                self.logger.robot_activity(
                    task.assigned_robot,
                    f"Assigned task {task.task_id}"
                )

    def complete_task(self, task_id):
        for task in self.tasks.tasks:
            if task.task_id == task_id:
                if task.status != "Assigned":
                    print("Task is not assigned.")
                    return

                robot = task.assigned_robot

                self.tasks.complete_task(task_id)
                self.scheduler.release_robot(robot)

                self.monitor.update_status(
                    robot, "Idle"
                )

                self.analytics.complete_task(robot)
                self.alerts.task_completed(task_id)

                self.logger.task_activity(
                    task_id, "Completed"
                )
                return

        print("Task not found.")

    def show_factory_report(self):
        print("\n===== FACTORY OPERATIONS =====")

        self.monitor.show_robot_status()
        self.analytics.show_report()
        self.logger.show_logs()


if __name__ == "__main__":
    factory = FactoryOperations()

    factory.create_task((0, 9), (9, 9), 3)
    factory.create_task((1, 1), (0, 0), 2)
    factory.create_task((8, 1), (9, 9), 1)

    factory.assign_tasks()

    factory.complete_task(1)

    factory.show_factory_report()
  
