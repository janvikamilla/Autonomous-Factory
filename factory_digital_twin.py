
import tkinter as tk
import random

root = tk.Tk()
root.title("AUTONOMOUS FACTORY - DIGITAL TWIN")
root.geometry("950x700")
root.configure(bg="#17202A")

CELL = 55
ROWS = 8
COLS = 14

robots = [
    {
        "name": "ROBO-01",
        "x": 1, "y": 2,
        "battery": 100,
        "temperature": 30,
        "distance": 100,
        "color": "#F1C40F"
    },
    {
        "name": "ROBO-02",
        "x": 1, "y": 5,
        "battery": 85,
        "temperature": 32,
        "distance": 100,
        "color": "#00BCD4"
    }
]

obstacles = {
    (4, 2), (4, 3), (4, 4),
    (8, 1), (8, 2), (8, 3),
    (6, 6), (7, 6)
}

running = False
production = 0
tick = 0

title = tk.Label(
    root,
    text="AUTONOMOUS FACTORY DIGITAL TWIN",
    font=("Arial", 20, "bold"),
    bg="#17202A",
    fg="white"
)
title.pack(pady=12)

canvas = tk.Canvas(
    root,
    width=COLS * CELL,
    height=ROWS * CELL,
    bg="#EAECEE"
)
canvas.pack(pady=10)

dashboard = tk.Frame(root, bg="#17202A")
dashboard.pack(fill="x", padx=15)

robot_info = []

for robot in robots:
    label = tk.Label(
        dashboard,
        text="",
        font=("Consolas", 11),
        bg="#263747",
        fg="white",
        width=42,
        height=5,
        justify="left"
    )
    label.pack(side="left", padx=5, pady=5)
    robot_info.append(label)

production_label = tk.Label(
    root,
    text="Production: 0 units",
    font=("Arial", 14, "bold"),
    bg="#17202A",
    fg="lime"
)
production_label.pack(pady=5)

status_label = tk.Label(
    root,
    text="Factory Status: STOPPED",
    font=("Arial", 13, "bold"),
    bg="#17202A",
    fg="cyan"
)
status_label.pack(pady=5)


def draw_factory():
    canvas.delete("all")

    for y in range(ROWS):
        for x in range(COLS):
            canvas.create_rectangle(
                x * CELL, y * CELL,
                (x + 1) * CELL, (y + 1) * CELL,
                outline="#ABB2B9"
            )

    for x, y in obstacles:
        canvas.create_rectangle(
            x * CELL, y * CELL,
            (x + 1) * CELL, (y + 1) * CELL,
            fill="#C0392B"
        )

    # Production zone
    canvas.create_rectangle(
        11 * CELL, 2 * CELL,
        13 * CELL, 5 * CELL,
        fill="#229954"
    )

    canvas.create_text(
        12 * CELL, 3 * CELL,
        text="PRODUCTION",
        fill="white",
        font=("Arial", 10, "bold")
    )

    # Charging station
    canvas.create_rectangle(
        0, 0,
        CELL, CELL,
        fill="#2980B9"
    )

    canvas.create_text(
        CELL // 2, CELL // 2,
        text="CH",
        fill="white"
    )

    for robot in robots:
        x, y = robot["x"], robot["y"]

        canvas.create_oval(
            x * CELL + 8, y * CELL + 8,
            (x + 1) * CELL - 8,
            (y + 1) * CELL - 8,
            fill=robot["color"],
            outline="black",
            width=2
        )

        canvas.create_text(
            x * CELL + CELL // 2,
            y * CELL + CELL // 2,
            text=robot["name"][-1],
            font=("Arial", 13, "bold")
        )


def update_dashboard():
    for i, robot in enumerate(robots):
        robot_info[i].config(
            text=(
                f"{robot['name']}\n"
                f"Battery: {robot['battery']}%\n"
                f"Temperature: {robot['temperature']} C\n"
                f"Distance Sensor: {robot['distance']} cm\n"
                f"Position: ({robot['x']}, {robot['y']})"
            )
        )

    production_label.config(
        text=f"Production: {production} units"
    )

    draw_factory()


def move_factory():
    global production, tick

    if not running:
        return

    tick += 1

    occupied = {
        (robot["x"], robot["y"])
        for robot in robots
    }

    for robot in robots:
        robot["distance"] = random.randint(10, 100)
        robot["temperature"] += random.choice([-1, 0, 1])

        if robot["battery"] <= 0:
            continue

        if robot["distance"] < 20:
            continue

        directions = [
            (1, 0), (0, 1),
            (-1, 0), (0, -1)
        ]

        random.shuffle(directions)

        for dx, dy in directions:
            nx = robot["x"] + dx
            ny = robot["y"] + dy

            if not (0 <= nx < COLS and 0 <= ny < ROWS):
                continue

            if (nx, ny) in obstacles or (nx, ny) in occupied:
                continue

            occupied.discard((robot["x"], robot["y"]))
            robot["x"], robot["y"] = nx, ny
            occupied.add((nx, ny))

            robot["battery"] -= 1
            break

    # Simulated production event
    if tick % 3 == 0:
        production += 1

    update_dashboard()

    if any(robot["battery"] <= 0 for robot in robots):
        status_label.config(
            text="Warning: A robot battery is empty!",
            fg="orange"
        )

    root.after(700, move_factory)


def start_factory():
    global running

    if running:
        return

    running = True
    status_label.config(
        text="Factory Status: RUNNING",
        fg="lime"
    )
    move_factory()


def stop_factory():
    global running

    running = False
    status_label.config(
        text="Factory Status: EMERGENCY STOP",
        fg="red"
    )


def reset_factory():
    global running, production, tick

    running = False
    production = 0
    tick = 0

    robots[0].update({
        "x": 1, "y": 2,
        "battery": 100,
        "temperature": 30,
        "distance": 100
    })

    robots[1].update({
        "x": 1, "y": 5,
        "battery": 85,
        "temperature": 32,
        "distance": 100
    })

    status_label.config(
        text="Factory Status: RESET",
        fg="cyan"
    )

    update_dashboard()


buttons = tk.Frame(root, bg="#17202A")
buttons.pack(pady=12)

tk.Button(
    buttons,
    text="START FACTORY",
    command=start_factory,
    bg="#229954",
    fg="white",
    font=("Arial", 11, "bold"),
    padx=12,
    pady=8
).pack(side="left", padx=8)

tk.Button(
    buttons,
    text="EMERGENCY STOP",
    command=stop_factory,
    bg="#C0392B",
    fg="white",
    font=("Arial", 11, "bold"),
    padx=12,
    pady=8
).pack(side="left", padx=8)

tk.Button(
    buttons,
    text="RESET",
    command=reset_factory,
    bg="#2980B9",
    fg="white",
    font=("Arial", 11, "bold"),
    padx=12,
    pady=8
).pack(side="left", padx=8)

update_dashboard()
root.mainloop()
      
