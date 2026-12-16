
import random
import time

print("===== ROBOT SENSOR DASHBOARD =====")

for i in range(5):

    distance = random.randint(5, 100)
    battery = random.randint(10, 100)
    temperature = random.randint(25, 60)

    print("\n--- SENSOR READING", i + 1, "---")

    print("Obstacle Distance:", distance, "cm")
    print("Battery Level:", battery, "%")
    print("Motor Temperature:", temperature, "°C")

    if distance < 20:
        print("WARNING: Obstacle detected!")

    if battery < 20:
        print("WARNING: Low battery!")

    if temperature > 50:
        print("WARNING: Motor overheating!")

    if distance >= 20 and battery >= 20 and temperature <= 50:
        print("Robot Status: NORMAL")

    time.sleep(1)

print("\nSensor monitoring completed!")
