
class FactoryAlerts:
    def __init__(self):
        self.alert_history = []

    def generate_alert(self, message, level="INFO"):
        alert = {
            "level": level,
            "message": message
        }

        self.alert_history.append(alert)

        print(f"[{level}] {message}")

    def check_battery(self, robot_id, battery):
        if battery <= 10:
            self.generate_alert(
                f"{robot_id} battery critically low!",
                "CRITICAL"
            )

        elif battery <= 20:
            self.generate_alert(
                f"{robot_id} battery is low.",
                "WARNING"
            )

    def check_robot_status(self, robot_id, status):
        if status == "Inactive":
            self.generate_alert(
                f"{robot_id} is inactive.",
                "WARNING"
            )

    def task_completed(self, task_id):
        self.generate_alert(
            f"Task {task_id} completed successfully.",
            "SUCCESS"
        )

    def show_alert_history(self):
        print("\n===== FACTORY ALERT HISTORY =====")

        if not self.alert_history:
            print("No alerts recorded.")
            return

        for alert in self.alert_history:
            print(f"[{alert['level']}] {alert['message']}")


if __name__ == "__main__":
    alerts = FactoryAlerts()

    alerts.check_battery("Robot-01", 15)
    alerts.check_battery("Robot-02", 5)
    alerts.check_robot_status("Robot-03", "Inactive")
    alerts.task_completed(1)

    alerts.show_alert_history()
  
