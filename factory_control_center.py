
# CENTRAL AUTONOMOUS FACTORY CONTROL CENTER

import time

robots = {
    "ROBO-01": {"battery": 95, "status": "Available", "tasks": 0},
    "ROBO-02": {"battery": 70, "status": "Available", "tasks": 0},
    "ROBO-03": {"battery": 40, "status": "Available", "tasks": 0}
}

inventory = {
    "Motor": 10,
    "Sensor": 8,
    "Battery": 12,
    "Wheel": 20
}

def show_dashboard():
    print("\n========== FACTORY DASHBOARD ==========")

    for name, data in robots.items():
        print(
            name,
            "| Battery:", data["battery"], "%",
            "| Status:", data["status"],
            "| Tasks:", data["tasks"]
        )

    print("\nWarehouse Inventory:")
    for item, quantity in inventory.items():
        print(item, ":", quantity)

def assign_task():
    print("\nAvailable Products:", list(inventory.keys()))

    item = input("Enter product: ").strip().capitalize()

    if item not in inventory:
        print("Product not found!")
        return

    try:
        quantity = int(input("Enter quantity: "))
    except ValueError:
        print("Invalid quantity!")
        return

    if quantity <= 0:
        print("Quantity must be positive!")
        return

    if inventory[item] < quantity:
        print("Insufficient stock!")
        return

    available = [
        name for name, data in robots.items()
        if data["status"] == "Available"
        and data["battery"] >= 20
    ]

    if not available:
        print("No robot available!")
        return

    selected = max(
        available,
        key=lambda name: robots[name]["battery"]
    )

    robots[selected]["status"] = "Working"

    print("\nTask assigned to", selected)
    time.sleep(1)

    inventory[item] -= quantity
    robots[selected]["battery"] -= 20
    robots[selected]["tasks"] += 1

    robots[selected]["status"] = "Available"

    print("Delivery completed successfully!")

    if robots[selected]["battery"] <= 40:
        robots[selected]["status"] = "Charging"
        print(selected, "is charging...")
        time.sleep(1)
        robots[selected]["battery"] = 100
        robots[selected]["status"] = "Available"
        print("Charging completed!")

def main():
    while True:
        print("\n===== AUTONOMOUS FACTORY =====")
        print("1. View Factory Dashboard")
        print("2. Assign Delivery Task")
        print("3. Exit")

        choice = input("\nEnter choice: ")

        if choice == "1":
            show_dashboard()

        elif choice == "2":
            assign_task()

        elif choice == "3":
            print("Factory shutting down...")
            break

        else:
            print("Invalid choice!")

main()
  
