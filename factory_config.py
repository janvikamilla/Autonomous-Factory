
# AUTONOMOUS FACTORY
# Central Factory Configuration

FACTORY_NAME = "Autonomous Smart Factory"

GRID_ROWS = 10
GRID_COLUMNS = 10

CHARGING_STATION = (0, 0)
PACKAGING_STATION = (9, 9)
STORAGE_STATION = (0, 9)

ROBOT_CONFIG = {
    "ROBO-01": {
        "speed": 2,
        "battery": 100,
        "capacity": 5
    },
    "ROBO-02": {
        "speed": 3,
        "battery": 100,
        "capacity": 4
    },
    "ROBO-03": {
        "speed": 2,
        "battery": 100,
        "capacity": 6
    }
}

BATTERY_WARNING_LEVEL = 20
BATTERY_CRITICAL_LEVEL = 10

MAX_ROBOTS = len(ROBOT_CONFIG)


def display_configuration():
    print("\n===== FACTORY CONFIGURATION =====")
    print("Factory:", FACTORY_NAME)
    print("Grid:", GRID_ROWS, "x", GRID_COLUMNS)

    print("\nRegistered Robots:")

    for robot_id, config in ROBOT_CONFIG.items():
        print("\nRobot:", robot_id)
        print("Speed:", config["speed"])
        print("Battery:", config["battery"], "%")
        print("Capacity:", config["capacity"])

    print("\nCharging Station:", CHARGING_STATION)
    print("Packaging Station:", PACKAGING_STATION)
    print("Storage Station:", STORAGE_STATION)


if __name__ == "__main__":
    display_configuration()
  
