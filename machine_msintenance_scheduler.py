
class MachineMaintenanceScheduler:

    def __init__(self, health_monitor):
        self.health_monitor = health_monitor
        self.maintenance_schedule = {}

    def check_machines(self):
        for machine_id, data in self.health_monitor.machines.items():

            status = data["status"]

            if status in ("Warning", "Critical"):
                if machine_id not in self.maintenance_schedule:
                    self.maintenance_schedule[machine_id] = {
                        "reason": status,
                        "maintenance_status": "Scheduled"
                    }

                    print(
                        f"Maintenance scheduled for {machine_id}."
                    )

    def complete_maintenance(self, machine_id):
        if machine_id not in self.maintenance_schedule:
            print("No maintenance scheduled for this machine.")
            return False

        self.maintenance_schedule[machine_id][
            "maintenance_status"
        ] = "Completed"

        self.health_monitor.machines[machine_id]["status"] = "Healthy"

        print(f"Maintenance completed for {machine_id}.")
        return True

    def show_schedule(self):
        print("\n===== MAINTENANCE SCHEDULE =====")

        if not self.maintenance_schedule:
            print("No maintenance scheduled.")
            return

        for machine_id, details in self.maintenance_schedule.items():
            print("\nMachine:", machine_id)
            print("Reason:", details["reason"])
            print("Status:", details["maintenance_status"])


if __name__ == "__main__":
    from machine_health_monitor import MachineHealthMonitor

    monitor = MachineHealthMonitor()

    monitor.register_machine("M01")
    monitor.register_machine("M02")

    monitor.update_readings("M01", 85, 12)
    monitor.update_readings("M02", 45, 2)

    scheduler = MachineMaintenanceScheduler(monitor)

    scheduler.check_machines()
    scheduler.show_schedule()

    scheduler.complete_maintenance("M01")
    scheduler.show_schedule()
    
