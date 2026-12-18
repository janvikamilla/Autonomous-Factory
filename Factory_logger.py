
from datetime import datetime


class FactoryLogger:
    def __init__(self):
        self.logs = []

    def record_event(self, event, level="INFO"):
        timestamp = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        log_entry = {
            "time": timestamp,
            "level": level,
            "event": event
        }

        self.logs.append(log_entry)

        print(f"[{timestamp}] [{level}] {event}")

    def robot_activity(self, robot_id, activity):
        self.record_event(
            f"{robot_id}: {activity}"
        )

    def task_activity(self, task_id, status):
        self.record_event(
            f"Task {task_id}: {status}"
        )

    def record_error(self, error):
        self.record_event(error, "ERROR")

    def show_logs(self):
        print("\n===== FACTORY EVENT LOGS =====")

        if not self.logs:
            print("No events recorded.")
            return

        for log in self.logs:
            print(
                f"[{log['time']}] "
                f"[{log['level']}] "
                f"{log['event']}"
            )


if __name__ == "__main__":
    logger = FactoryLogger()

    logger.robot_activity(
        "Robot-01", "Started navigation"
    )

    logger.task_activity(1, "Assigned")

    logger.robot_activity(
        "Robot-02", "Battery charging"
    )

    logger.record_error(
        "Obstacle detected on factory route"
    )

    logger.show_logs()
