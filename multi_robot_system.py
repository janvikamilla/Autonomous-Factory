
robots = {
    "ROBO-01": {"position": 0, "battery": 100},
    "ROBO-02": {"position": 0, "battery": 100}
}

tasks = {
    "ROBO-01": 5,
    "ROBO-02": 8
}

print("===== MULTI ROBOT FACTORY =====")

for name, robot in robots.items():

    destination = tasks[name]

    print("\n", name, "started delivery.")

    while robot["position"] < destination:

        robot["position"] += 1
        robot["battery"] -= 10

        print(name, "Position:", robot["position"])

    print(name, "completed delivery!")

print("\n===== FACTORY REPORT =====")

for name, robot in robots.items():
    print("\nRobot:", name)
    print("Final Position:", robot["position"])
    print("Battery:", robot["battery"], "%")

print("\nAll delivery tasks completed!")
