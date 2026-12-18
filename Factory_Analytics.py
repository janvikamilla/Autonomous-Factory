
class FactoryAnalytics:
    def __init__(self):
        self.total_tasks = 0
        self.completed_tasks = 0
        self.robot_performance = {}

    def add_task(self):
        self.total_tasks += 1

    def complete_task(self, robot_id):
        self.completed_tasks += 1

        if robot_id not in self.robot_performance:
            self.robot_performance[robot_id] = 0

        self.robot_performance[robot_id] += 1

    def get_completion_rate(self):
        if self.total_tasks == 0:
            return 0

        return (
            self.completed_tasks / self.total_tasks
        ) * 100

    def show_report(self):
        pending = self.total_tasks - self.completed_tasks

        print("\n===== FACTORY ANALYTICS =====")
        print("Total Tasks:", self.total_tasks)
        print("Completed Tasks:", self.completed_tasks)
        print("Pending Tasks:", pending)

        print(
            "Completion Rate:",
            round(self.get_completion_rate(), 2),
            "%"
        )

        print("\n===== ROBOT PERFORMANCE =====")

        for robot, count in self.robot_performance.items():
            print(f"{robot}: {count} tasks completed")


if __name__ == "__main__":
    analytics = FactoryAnalytics()

    analytics.add_task()
    analytics.add_task()
    analytics.add_task()

    analytics.complete_task("Robot-01")
    analytics.complete_task("Robot-02")

    analytics.show_report()
