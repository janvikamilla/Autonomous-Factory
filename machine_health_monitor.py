
class MachineHealthMonitor:

    def __init__(self):
        self.machines = {}
        self.health_history = []

    def register_machine(self, machine_id):
        self.machines[machine_id] = {
            "temperature": 25,
            "vibration": 0,
            "status": "Healthy"
        }

        print(f"Machine {machine_id} registered.")

    def update_readings(self, machine_id, temperature, vibration):

        if machine_id not in self.machines:
            print("Machine not found.")
            return False

        if temperature < 0 or vibration < 0:
            print("Invalid sensor readings.")
            return False

        machine = self.machines[machine_id]

        machine["temperature"] = temperature
        machine["vibration"] = vibration

        if temperature > 80 or vibration > 10:
            machine["status"] = "Critical"
            print("CRITICAL: Maintenance required!")

        elif temperature > 60 or vibration > 5:
            machine["status"] = "Warning"
            print("WARNING: Abnormal machine readings.")

        else:
            machine["status"] = "Healthy"
            print("Machine operating normally.")

        self.health_history.append({
            "machine_id": machine_id,
            "temperature": temperature,
            "vibration": vibration,
            "status": machine["status"]
        })

        return True

    def show_machine_status(self):

        print("\n===== MACHINE HEALTH REPORT =====")

        for machine_id, data in self.machines.items():
            print("\nMachine:", machine_id)
            print("Temperature:", data["temperature"], "°C")
            print("Vibration:", data["vibration"])
            print("Status:", data["status"])

    def show_alerts(self):

        print("\n===== MACHINE ALERTS =====")

        alerts = [
            record for record in self.health_history
            if record["status"] != "Healthy"
        ]

        if not alerts:
            print("No machine alerts.")
            return

        for alert in alerts:
            print(
                alert["machine_id"],
                "->",
                alert["status"]
            )


if __name__ == "__main__":

    monitor = MachineHealthMonitor()

    monitor.register_machine("M01")
    monitor.register_machine("M02")

    monitor.update_readings("M01", 45, 2)
    monitor.update_readings("M02", 85, 12)

    monitor.show_machine_status()
    monitor.show_alerts()
    
