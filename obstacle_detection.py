
print("===== OBSTACLE DETECTION SYSTEM =====")

obstacles = [3, 6, 9]

position = 0

while position < 10:

    print("\nRobot Position:", position)

    if position + 1 in obstacles:
        print("OBSTACLE DETECTED!")
        print("Robot stopping for safety.")
        break

    position += 1
    print("Path clear. Moving forward.")

print("\nObstacle detection completed!")
