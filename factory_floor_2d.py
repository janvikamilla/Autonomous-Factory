
import tkinter as tk

root = tk.Tk()
root.title("Autonomous Factory - 2D Simulation")
root.geometry("750x650")
root.configure(bg="#17202A")

CELL = 50
ROWS = 10
COLS = 12

canvas = tk.Canvas(
    root,
    width=COLS * CELL,
    height=ROWS * CELL,
    bg="#EAECEE"
)
canvas.pack(pady=15)

battery = 100
robot_x = 1
robot_y = 1

obstacles = [
    (3, 2), (3, 3), (3, 4),
    (6, 5), (7, 5), (8, 5),
    (9, 2), (9, 3)
]

charging_station = (1, 8)
destination = (10, 8)

battery_label = tk.Label(
    root, text="Battery: 100%",
    font=("Arial", 14, "bold"),
    bg="#17202A", fg="lime"
)
battery_label.pack()

position_label = tk.Label(
    root, text="Position: (1, 1)",
    font=("Arial", 12),
    bg="#17202A", fg="white"
)
position_label.pack()

status_label = tk.Label(
    root, text="Status: READY",
    font=("Arial", 12),
    bg="#17202A", fg="cyan"
)
status_label.pack()


def draw_floor():
    canvas.delete("all")

    for row in range(ROWS):
        for col in range(COLS):
            x1 = col * CELL
            y1 = row * CELL

            canvas.create_rectangle(
                x1, y1,
                x1 + CELL, y1 + CELL,
                outline="#ABB2B9"
            )

    for x, y in obstacles:
        canvas.create_rectangle(
            x * CELL, y * CELL,
            (x + 1) * CELL, (y + 1) * CELL,
            fill="#C0392B"
        )

    x, y = charging_station
    canvas.create_rectangle(
        x * CELL, y * CELL,
        (x + 1) * CELL, (y + 1) * CELL,
        fill="#27AE60"
    )
    canvas.create_text(
        x * CELL + 25, y * CELL + 25,
        text="CH", fill="white"
    )

    x, y = destination
    canvas.create_rectangle(
        x * CELL, y * CELL,
        (x + 1) * CELL, (y + 1) * CELL,
        fill="#2980B9"
    )
    canvas.create_text(
        x * CELL + 25, y * CELL + 25,
        text="GOAL", fill="white",
        font=("Arial", 8, "bold")
    )

    canvas.create_oval(
        robot_x * CELL + 8,
        robot_y * CELL + 8,
        (robot_x + 1) * CELL - 8,
        (robot_y + 1) * CELL - 8,
        fill="#F1C40F",
        outline="black",
        width=2
    )
    canvas.create_text(
        robot_x * CELL + 25,
        robot_y * CELL + 25,
        text="R",
        font=("Arial", 14, "bold")
    )


def move(dx, dy):
    global robot_x, robot_y, battery

    if battery < 10:
        status_label.config(text="LOW BATTERY!")
        return

    new_x = robot_x + dx
    new_y = robot_y + dy

    if not (0 <= new_x < COLS and 0 <= new_y < ROWS):
        status_label.config(text="Factory boundary reached!")
        return

    if (new_x, new_y) in obstacles:
        status_label.config(text="Obstacle detected!")
        return

    robot_x = new_x
    robot_y = new_y
    battery -= 10

    if (robot_x, robot_y) == destination:
        status_label.config(text="Delivery completed!")
    else:
        status_label.config(text="Robot moving...")

    update_dashboard()


def update_dashboard():
    battery_label.config(text=f"Battery: {battery}%")
    position_label.config(
        text=f"Position: ({robot_x}, {robot_y})"
    )
    draw_floor()


def charge():
    global battery

    if (robot_x, robot_y) == charging_station:
        battery = 100
        status_label.config(text="Robot fully charged!")
        update_dashboard()
    else:
        status_label.config(
            text="Move to charging station first!"
        )


controls = tk.Frame(root, bg="#17202A")
controls.pack(pady=10)

tk.Button(
    controls, text="UP",
    command=lambda: move(0, -1),
    width=8
).grid(row=0, column=1, padx=5, pady=5)

tk.Button(
    controls, text="LEFT",
    command=lambda: move(-1, 0),
    width=8
).grid(row=1, column=0, padx=5, pady=5)

tk.Button(
    controls, text="DOWN",
    command=lambda: move(0, 1),
    width=8
).grid(row=1, column=1, padx=5, pady=5)

tk.Button(
    controls, text="RIGHT",
    command=lambda: move(1, 0),
    width=8
).grid(row=1, column=2, padx=5, pady=5)

tk.Button(
    root, text="CHARGE ROBOT",
    command=charge,
    bg="#27AE60", fg="white",
    font=("Arial", 11, "bold")
).pack(pady=5)

draw_floor()
root.mainloop()
