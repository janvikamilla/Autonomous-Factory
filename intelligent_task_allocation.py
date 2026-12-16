
import tkinter as tk
import random

root = tk.Tk()
root.title("Intelligent Factory Task Allocation")
root.geometry("850x650")
root.configure(bg="#17202A")

robots = [
    {"name": "ROBO-01", "x": 1, "y": 1,
     "battery": 100, "workload": 0, "color": "#F1C40F"},

    {"name": "ROBO-02", "x": 10, "y": 1,
     "battery": 85, "workload": 0, "color": "#00BCD4"},

    {"name": "ROBO-03", "x": 5, "y": 7,
     "battery": 70, "workload": 0, "color": "#E67E22"}
]

jobs = [
    {"name": "Motor Delivery", "x": 10, "y": 7},
    {"name": "Sensor Delivery", "x": 1, "y": 7},
    {"name": "Battery Delivery", "x": 6, "y": 3}
]

CELL = 50
completed = 0
running = False

canvas = tk.Canvas(
    root, width=700, height=450,
    bg="#EAECEE"
)
canvas.pack(pady=12)

title = tk.Label(
    root,
    text="INTELLIGENT TASK ALLOCATION",
    font=("Arial", 18, "bold"),
    bg="#17202A", fg="white"
)
title.pack(pady=8)

info = tk.Label(
    root, text="Completed Jobs: 0",
    font=("Arial", 13, "bold"),
    bg="#17202A", fg="lime"
)
info.pack()

status = tk.Label(
    root, text="Factory Ready",
    font=("Arial", 11),
    bg="#17202A", fg="cyan"
)
status.pack(pady=5)

robot_info = tk.Label(
    root, text="",
    font=("Consolas", 10),
    bg="#263747", fg="white",
    justify="left"
)
robot_info.pack(pady=8)


def distance(robot, job):
    return (
        abs(robot["x"] - job["x"])
        + abs(robot["y"] - job["y"])
    )


def draw():
    canvas.delete("all")

    for y in range(9):
        for x in range(14):
            canvas.create_rectangle(
                x * CELL, y * CELL,
                (x + 1) * CELL, (y + 1) * CELL,
                outline="#ABB2B9"
            )

    for job in jobs:
        x, y = job["x"], job["y"]

        canvas.create_rectangle(
            x * CELL + 5, y * CELL + 5,
            (x + 1) * CELL - 5,
            (y + 1) * CELL - 5,
            fill="#27AE60"
        )

        canvas.create_text(
            x * CELL + 25, y * CELL + 25,
            text="JOB",
            fill="white",
            font=("Arial", 9, "bold")
        )

    for robot in robots:
        x, y = robot["x"], robot["y"]

        canvas.create_oval(
            x * CELL + 7, y * CELL + 7,
            (x + 1) * CELL - 7,
            (y + 1) * CELL - 7,
            fill=robot["color"],
            outline="black"
        )

        canvas.create_text(
            x * CELL + 25, y * CELL + 25,
            text=robot["name"][-1],
            font=("Arial", 12, "bold")
        )


def update_info():
    lines = []

    for robot in robots:
        lines.append(
            f"{robot['name']} | Battery: {robot['battery']}% "
            f"| Workload: {robot['workload']}"
        )

    robot_info.config(text="\n".join(lines))
    info.config(text=f"Completed Jobs: {completed}")
    draw()


def allocate_jobs():
    global completed

    if not jobs:
        status.config(text="All jobs completed!", fg="lime")
        return

    job = jobs[0]

    available = [
        robot for robot in robots
        if robot["battery"] >= 20
    ]

    if not available:
        status.config(text="No robot has enough battery!", fg="red")
        return

    # Lower score is better.
    def robot_score(robot):
        return (
            distance(robot, job)
            + robot["workload"] * 3
            + (100 - robot["battery"]) / 10
        )

    selected = min(available, key=robot_score)

    status.config(
        text=f"{selected['name']} assigned to {job['name']}",
        fg="cyan"
    )

    # Simulate job completion.
    selected["x"] = job["x"]
    selected["y"] = job["y"]

    selected["battery"] -= 15
    selected["workload"] += 1

    jobs.pop(0)
    completed += 1

    update_info()

    if jobs:
        root.after(1200, allocate_jobs)
    else:
        status.config(text="Factory tasks completed!", fg="lime")


def start():
    global running

    if running:
        return

    running = True
    allocate_jobs()


def reset():
    global completed, running, jobs

    running = False
    completed = 0

    robots[0].update(x=1, y=1, battery=100, workload=0)
    robots[1].update(x=10, y=1, battery=85, workload=0)
    robots[2].update(x=5, y=7, battery=70, workload=0)

    jobs = [
        {"name": "Motor Delivery", "x": 10, "y": 7},
        {"name": "Sensor Delivery", "x": 1, "y": 7},
        {"name": "Battery Delivery", "x": 6, "y": 3}
    ]

    status.config(text="Factory Reset", fg="cyan")
    update_info()


buttons = tk.Frame(root, bg="#17202A")
buttons.pack(pady=10)

tk.Button(
    buttons, text="START ALLOCATION",
    command=start,
    bg="#229954", fg="white",
    font=("Arial", 11, "bold"),
    padx=12, pady=8
).pack(side="left", padx=8)

tk.Button(
    buttons, text="RESET",
    command=reset,
    bg="#C0392B", fg="white",
    font=("Arial", 11, "bold"),
    padx=12, pady=8
).pack(side="left", padx=8)

update_info()
root.mainloop()
      
