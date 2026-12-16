
# Smart Warehouse Task Scheduler

inventory = {
    "Motor": 10,
    "Sensor": 8,
    "Battery": 12,
    "Wheel": 20
}

robots = {
    "ROBO-01": 100,
    "ROBO-02": 75,
    "ROBO-03": 50
}

tasks = []

print("=" * 45)
print(" SMART WAREHOUSE TASK SCHEDULER ")
print("=" * 45)

# Add delivery requests
while True:
    print("\nAvailable Products:", list(inventory.keys()))

    item = input("Enter product name (or done): ").strip().capitalize()

    if item == "Done":
        break

    if item not in inventory:
        print("Product not found!")
        continue

    try:
        quantity = int(input("Enter quantity: "))
        priority = input("Priority (High/Medium/Low): ").strip().capitalize()

        if quantity <= 0 or priority not in ["High", "Medium", "Low"]:
            print("Invalid quantity or priority!")
            continue

        if quantity > inventory[item]:
            print("Not enough stock!")
            continue

        tasks.append({
            "item": item,
            "quantity": quantity,
            "priority": priority
        })

        print("Task added successfully!")

    except ValueError:
        print("Please enter a valid number.")

# Priority order
priority_order = {
    "High": 1,
    "Medium": 2,
    "Low": 3
}

tasks.sort(key=lambda task: priority_order[task["priority"]])

print("\n========== TASK EXECUTION ==========")

for task in tasks:
    print("\nTask:", task["item"])
    print("Priority:", task["priority"])

    available_robots = [
        robot for robot in robots
        if robots[robot] >= 20
    ]

    if not available_robots:
        print("No robot has enough battery!")
        continue

    # Select robot with highest battery
    selected_robot = max(
        available_robots,
        key=lambda robot: robots[robot]
    )

    print("Assigned Robot:", selected_robot)

    inventory[task["item"]] -= task["quantity"]

    battery_used = 20
    robots[selected_robot] -= battery_used

    print("Delivery Completed!")
    print("Battery Remaining:", robots[selected_robot], "%")

    # Automatic charging
    if robots[selected_robot] <= 40:
        print("Low battery! Robot returning to charging station...")
        robots[selected_robot] = 100
        print("Robot fully charged!")

print("\n========== FINAL REPORT ==========")

print("\nRemaining Inventory:")
for item, quantity in inventory.items():
    print(item, ":", quantity)

print("\nRobot Battery Status:")
for robot, battery in robots.items():
    print(robot, ":", battery, "%")

print("\nAll Tasks Processed!")
print("Warehouse Scheduler Closed.")
