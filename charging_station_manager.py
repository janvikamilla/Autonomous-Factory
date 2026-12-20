
class ChargingStationManager:
    def __init__(self, capacity=1):
        self.capacity = capacity
        self.charging_robots = []
        self.waiting_queue = []

    def request_charging(self, robot_id, battery):
        if robot_id in self.charging_robots:
            print(f"{robot_id} is already charging.")
            return

        if robot_id in self.waiting_queue:
            print(f"{robot_id} is already in the queue.")
            return

        if battery >= 80:
            print(f"{robot_id} does not need charging.")
            return

        if len(self.charging_robots) < self.capacity:
            self.charging_robots.append(robot_id)
            print(f"{robot_id} started charging.")
        else:
            self.waiting_queue.append(robot_id)
            print(f"{robot_id} added to waiting queue.")

    def charge_robot(self, robot_id, battery):
        if robot_id not in self.charging_robots:
            print("Robot is not connected to the charging station.")
            return battery

        battery = min(100, battery + 20)

        print(f"{robot_id} battery: {battery}%")

        if battery == 100:
            self.finish_charging(robot_id)

        return battery

    def finish_charging(self, robot_id):
        if robot_id in self.charging_robots:
            self.charging_robots.remove(robot_id)
            print(f"{robot_id} charging completed.")

            if self.waiting_queue:
                next_robot = self.waiting_queue.pop(0)
                self.charging_robots.append(next_robot)
                print(f"{next_robot} started charging.")

    def show_status(self):
        print("\n===== CHARGING STATION STATUS =====")
        print("Currently Charging:", self.charging_robots)
        print("Waiting Queue:", self.waiting_queue)


if __name__ == "__main__":
    station = ChargingStationManager(capacity=1)

    batteries = {
        "Robot-01": 30,
        "Robot-02": 15,
        "Robot-03": 65
    }

    for robot, battery in batteries.items():
        station.request_charging(robot, battery)

    station.show_status()

    batteries["Robot-01"] = station.charge_robot(
        "Robot-01", batteries["Robot-01"]
    )

    batteries["Robot-01"] = station.charge_robot(
        "Robot-01", batteries["Robot-01"]
    )

    station.show_status()
  
