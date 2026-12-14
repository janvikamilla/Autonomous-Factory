
print("===== AUTONOMOUS DELIVERY ROBOT =====")

battery = 100
position = 0
package_picked = False

destination = 5

print("Robot started!")
print("Package location: 2")
print("Delivery location:", destination)

while position < destination:

    position += 1
    battery -= 10

    print("\nRobot Position:", position)

    if position == 2:
        package_picked = True
        print("Package picked up successfully!")

    if position == destination and package_picked:
        print("Package delivered successfully!")

    if battery <= 0:
        print("Battery exhausted!")
        break

print("\n===== DELIVERY REPORT =====")
print("Final Position:", position)
print("Battery Remaining:", battery, "%")
print("Package Delivered:", package_picked and position == destination)
