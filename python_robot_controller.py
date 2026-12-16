
import subprocess

robot = subprocess.Popen(
    ["robot_bridge.exe"],
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    text=True,
    bufsize=1
)

def send_command(command):
    robot.stdin.write(command + "\n")
    robot.stdin.flush()

    response = robot.stdout.readline().strip()
    print("C ENGINE RESPONSE:", response)

while True:
    print("\n===== PYTHON ROBOT CONTROLLER =====")
    print("1. Move Forward")
    print("2. Move Backward")
    print("3. Robot Status")
    print("4. Charge Robot")
    print("5. Exit")

    choice = input("Enter choice: ")

    commands = {
        "1": "FORWARD",
        "2": "BACKWARD",
        "3": "STATUS",
        "4": "CHARGE"
    }

    if choice in commands:
        send_command(commands[choice])

    elif choice == "5":
        send_command("EXIT")
        break

    else:
        print("Invalid choice!")

robot.stdin.close()
robot.wait()
