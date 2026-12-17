
# AUTONOMOUS FACTORY
# Smart Battery Management System

from factory_config import BATTERY_WARNING_LEVEL, BATTERY_CRITICAL_LEVEL


class BatteryManager:

    def __init__(self, robot_id, initial_charge=100):
        self.robot_id = robot_id
        self.battery = initial_charge
        self.charging = False

    def consume_energy(self, amount=1):

        if self.charging:
            print("Robot is charging!")
            return

        self.battery = max(0, self.battery - amount)

        print(f"{self.robot_id} Battery: {self.battery}%")

        self.check_battery()

    def check_battery(self):

        if self.battery <= BATTERY_CRITICAL_LEVEL:
            print("CRITICAL: Emergency charging required!")
            return "CRITICAL"

        elif self.battery <= BATTERY_WARNING_LEVEL:
            print("WARNING: Low battery detected!")
            return "LOW"

        return "NORMAL"

    def start_charging(self):

        self.charging = True
        print(f"{self.robot_id} connected to charging station.")

    def charge(self, amount=10):

        if not self.charging:
            print("Robot is not connected to charger.")
            return

        self.battery = min(100, self.battery + amount)

        print(f"Charging... Battery: {self.battery}%")

        if self.battery == 100:
            self.charging = False
            print("Battery fully charged!")

    def get_battery(self):
        return self.battery


if __name__ == "__main__":

    robot_battery = BatteryManager("ROBO-01")

    for _ in range(85):
        robot_battery.consume_energy()

    robot_battery.start_charging()

    for _ in range(10):
        robot_battery.charge()

    print("\nFinal Battery:", robot_battery.get_battery(), "%")
  
