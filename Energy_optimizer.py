
class EnergyOptimizer:
    def __init__(self):
        self.robot_energy = {}

    def register_robot(self, robot_id, battery=100):
        self.robot_energy[robot_id] = battery

    def update_battery(self, robot_id, battery):
        if robot_id in self.robot_energy:
            self.robot_energy[robot_id] = max(
                0, min(100, battery)
            )

    def record_energy_usage(self, robot_id, energy_used):
        if robot_id in self.robot_energy:
            current = self.robot_energy[robot_id]

            self.robot_energy[robot_id] = max(
                0, current - energy_used
            )

    def find_best_robot(self):
        available = {
            robot: battery
            for robot, battery in self.robot_energy.items()
            if battery > 20
        }

        if not available:
            return None

        return max(available, key=available.get)

    def get_robots_needing_charge(self):
        return [
            robot
            for robot, battery in self.robot_energy.items()
            if battery <= 20
        ]

    def show_energy_report(self):
        print("\n===== ENERGY REPORT =====")

        for robot, battery in self.robot_energy.items():
            print(f"{robot}: {battery}% battery")

        print("\nRecommended Robot:", self.find_best_robot())


if __name__ == "__main__":
    optimizer = EnergyOptimizer()

    optimizer.register_robot("Robot-01", 85)
    optimizer.register_robot("Robot-02", 15)
    optimizer.register_robot("Robot-03", 65)

    optimizer.record_energy_usage("Robot-01", 20)

    optimizer.show_energy_report()

    print(
        "\nRobots needing charge:",
        optimizer.get_robots_needing_charge()
    )
