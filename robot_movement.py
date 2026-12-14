
print("===== ROBOT MOVEMENT SYSTEM =====")

position = 0
battery = 100

while True:
    print("\nCurrent Position:", position)
    print("Battery:", battery, "%")

    print("\n1. Move Forward")
    print("2. Move Backward")
    print("3. Stop Robot")

    choice = input("Enter command: ")

    if choice == "1":
        if battery >= 10:
            position += 1
            battery -= 10
            print("Robot moved forward!")
        else:
            print("Low battery!")

    elif choice == "2":
        if battery >= 10:
            position -= 1
            battery -= 10
            print("Robot moved backward!")
        else:
            print("Low battery!")

    elif choice == "3":
        print("Robot stopped!")
        break

    else:
        print("Invalid command!")

print("\nFinal Position:", position)
print("Remaining Battery:", battery, "%")
