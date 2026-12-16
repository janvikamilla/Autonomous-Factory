
import tkinter as tk

# SMART ROBOT BATTERY MANAGEMENT SYSTEM

root = tk.Tk()
root.title("Autonomous Factory - Smart Charging")
root.geometry("850x570")
root.configure(bg="#17202A")

WIDTH = 760
HEIGHT = 300

canvas = tk.Canvas(
    root,
    width=WIDTH,
    height=HEIGHT,
    bg="#EAECEE"
)
canvas.pack(pady=15)

robots = [
    {
        "name": "ROBO-01",
        "x": 1,
        "y": 2,
        "battery": 100,
        "goal": 11,
        "charger": 0,
        "mode": "WORKING",
        "color": "#F1C40F",
        "completed": 0
    },
    {
        "name": "ROBO-02",
        "x": 10,
        "y": 4,
        "battery": 65,
        "goal": 0,
        "charger": 11,
        "mode": "WORKING",
        "color": "#00BCD4",
        "completed": 0
    }
]

running = False
robot_labels = []

title = tk.Label(
    root,
    text="SMART ROBOT CHARGING SYSTEM",
    font=("Arial", 19, "bold"),
    bg="#17202A",
    fg="white"
)
title.pack(pady=10)

for robot in robots:
    label = tk.Label(
        root,
        text="",
        font=("Consolas", 11, "bold"),
        bg="#263747",
        fg="white",
        width=55,
        height=4,
        justify="left"
    )
    label.pack(pady=5)
    robot_labels.append(label)

status = tk.Label(
    root,
    text="System Ready",
    font=("Arial", 12, "bold"),
    bg="#17202A",
    fg="cyan"
)
status.pack(pady=10)


def draw_factory():
    canvas.delete("all")

    for y in [2, 4]:
        canvas.create_line(
            30, y * 45,
            730, y * 45,
            fill="#7F8C8D",
            width=3
        )

    # Charging stations
    for x in [0, 11]:
        for y in [2, 4]:
            canvas.create_rectangle(
                30 + x * 63,
                y * 45 - 18,
                30 + x * 63 + 35,
                y * 45 + 18,
                fill="#229954"
            )

    # Robot positions
    for robot in robots:
        x = 30 + robot["x"] * 63
        y = robot["y"] * 45

        canvas.create_oval(
            x - 17, y - 17,
            x + 17, y + 17,
            fill=robot["color"],
            outline="black",
            width=2
        )

        canvas.create_text(
            x, y,
            text=robot["name"][-1],
            font=("Arial", 12, "bold")
        )

    canvas.create_text(
        65, 15,
        text="CHARGER",
        fill="#229954",
        font=("Arial", 9, "bold")
    )

    canvas.create_text(
        690, 15,
        text="CHARGER",
        fill="#229954",
        font=("Arial", 9, "bold")
    )


def update_dashboard():
    for i, robot in enumerate(robots):
        robot_labels[i].config(
            text=(
                f"{robot['name']} | Battery: {robot['battery']}%\n"
                f"Mode: {robot['mode']}\n"
                f"Completed Deliveries: {robot['completed']}"
            )
        )

    draw_factory()


def update_robot(robot):
    if robot["mode"] == "WORKING":

        if robot["battery"] <= 30:
            robot["mode"] = "RETURNING"
            return

        direction = 1 if robot["goal"] > robot["x"] else -1

        robot["x"] += direction
        robot["battery"] = max(0, robot["battery"] - 5)

        if robot["x"] == robot["goal"]:
            robot["completed"] += 1
            robot["mode"] = "COMPLETED"

    elif robot["mode"] == "RETURNING":

        direction = (
            1 if robot["charger"] > robot["x"] else -1
        )

        if robot["x"] != robot["charger"]:
            robot["x"] += direction
            robot["battery"] = max(0, robot["battery"] - 5)
        else:
            robot["mode"] = "CHARGING"

    elif robot["mode"] == "CHARGING":

        robot["battery"] = min(
            100,
            robot["battery"] + 20
        )

        if robot["battery"] == 100:
            robot["mode"] = "WORKING"


def simulate():
    if not running:
        return

    for robot in robots:
        update_robot(robot)

    update_dashboard()

    modes = [robot["mode"] for robot in robots]

    if all(mode == "COMPLETED" for mode in modes):
        status.config(
            text="All deliveries completed!",
            fg="lime"
        )
        return

    if "CHARGING" in modes:
        status.config(
            text="Robot charging in progress...",
            fg="orange"
        )
    elif "RETURNING" in modes:
        status.config(
            text="Low battery! Returning to charger...",
            fg="orange"
        )
    else:
        status.config(
            text="Robots performing delivery tasks...",
            fg="lime"
        )

    root.after(600, simulate)


def start():
    global running

    if running:
        return

    if all(robot["mode"] == "COMPLETED" for robot in robots):
        status.config(text="Reset before starting again!")
        return

    running = True
    status.config(text="Factory Running", fg="lime")
    simulate()


def stop():
    global running
    running = False
    status.config(text="Simulation Paused", fg="red")


def reset():
    global running

    running = False

    robots[0].update({
        "x": 1,
        "battery": 100,
        "mode": "WORKING",
        "completed": 0
    })

    robots[1].update({
        "x": 10,
        "battery": 65,
        "mode": "WORKING",
        "completed": 0
    })

    status.config(text="System Reset", fg="cyan")
    update_dashboard()


buttons = tk.Frame(root, bg="#17202A")
buttons.pack(pady=12)

tk.Button(
    buttons,
    text="START",
    command=start,
    bg="#229954",
    fg="white",
    width=12
).pack(side="left", padx=8)

tk.Button(
    buttons,
    text="PAUSE",
    command=stop,
    bg="#C0392B",
    fg="white",
    width=12
).pack(side="left", padx=8)

tk.Button(
    buttons,
    text="RESET",
    command=reset,
    bg="#2980B9",
    fg="white",
    width=12
).pack(side="left", padx=8)

update_dashboard()
root.mainloop()
          
