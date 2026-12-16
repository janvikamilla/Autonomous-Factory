
# Smart Warehouse Inventory & Robot Task Allocation

inventory = {
    "Motor": 10,
    "Sensor": 8,
    "Battery": 12,
    "Wheel": 20
}

robots = {
    "ROBO-01": "Available",
    "ROBO-02": "Available",
    "ROBO-03": "Available"
}

print("=" * 45)
print(" SMART WAREHOUSE MANAGEMENT SYSTEM ")
print("=" * 45)

print("\nCurrent Warehouse Inventory:")
for item, quantity in inventory.items():
    print(item, ":", quantity)

print("\nAvailable Robots:")
for robot, status in robots.items():
    print(robot, "-", status)

print("\n--- New Delivery Request ---")

item = input("Enter product name: ").capitalize()
quantity = int(input("Enter quantity: "))

if item not in inventory:
    print("\nProduct not found in warehouse.")

elif quantity <= 0:
    print("\nInvalid quantity.")

elif inventory[item] < quantity:
    print("\nInsufficient stock!")
    print("Available stock:", inventory[item])

else:
    assigned_robot = None

    for robot in robots:
        if robots[robot] == "Available":
            assigned_robot = robot
            break

    if assigned_robot is None:
        print("\nNo robot available right now.")

    else:
        robots[assigned_robot] = "Busy"

        print("\nTask Assigned Successfully!")
        print("Assigned Robot:", assigned_robot)
        print("Picking:", quantity, item)

        inventory[item] -= quantity

        print("\nDelivery Completed!")
        print("Robot:", assigned_robot)
        print("Remaining Stock:", inventory[item])

        robots[assigned_robot] = "Available"

print("\n--- Final Warehouse Status ---")

for item, quantity in inventory.items():
    print(item, ":", quantity)

for robot, status in robots.items():
    print(robot, "-", status)

print("\nWarehouse System Closed.")
