
import tkinter as tk
from collections import deque

root = tk.Tk()
root.title("Autonomous Factory - AI Navigation")
root.geometry("750x520")
root.resizable(False, False)

canvas = tk.Canvas(root, width=750, height=430, bg="#263238")
canvas.pack()

canvas.create_rectangle(20, 20, 730, 410, outline="white", width=3)

obstacles = [
    (180, 100, 250, 170),
    (350, 220, 430, 290),
    (520, 80, 590, 150)
]

for x1, y1, x2, y2 in obstacles:
    canvas.create_rectangle(
        x1, y1, x2, y2, fill="red"
    )

canvas.create_rectangle(
    650, 330, 700, 380, fill="green"
)
canvas.create_text(675, 355, text="GOAL", fill="white")

robot = canvas.create_rectangle(
    50, 50, 90, 90, fill="cyan"
)

status = tk.Label(
    root, text="AI Navigation: READY",
    font=("Arial", 13)
)
status.pack(pady=8)

battery_label = tk.Label(
    root, text="Battery: 100%",
    font=("Arial", 12)
)
battery_label.pack()

CELL = 10
START = (50, 50)
GOAL = (610, 290)
battery = 100


def valid(x, y):
    if x < 20 or y < 20 or x + 40 > 730 or y + 40 > 410:
        return False

    for ox1, oy1, ox2, oy2 in obstacles:
        if (x < ox2 and x + 40 > ox1 and
                y < oy2 and y + 40 > oy1):
            return False

    return True


def find_path():
    queue = deque([(START, [START])])
    visited = {START}

    while queue:
        (x, y), path = queue.popleft()

        if (x, y) == GOAL:
            return path

        moves = [
            (x + CELL, y),
            (x - CELL, y),
            (x, y + CELL),
            (x, y - CELL)
        ]

        for nx, ny in moves:
            if (nx, ny) not in visited and valid(nx, ny):
                visited.add((nx, ny))
                queue.append(((nx, ny), path + [(nx, ny)]))

    return None


def start_navigation():
    global battery

    path = find_path()

    if path is None:
        status.config(text="No safe route found!")
        return

    status.config(text="AI found a safe route!")

    def move_step(index):
        global battery

        if index >= len(path):
            status.config(text="DELIVERY SUCCESSFUL!")
            return

        if battery <= 0:
            status.config(text="Battery exhausted!")
            return

        x, y = path[index]

        canvas.coords(robot, x, y, x + 40, y + 40)

        battery -= 1
        battery_label.config(text=f"Battery: {battery}%")

        status.config(text=f"Autonomous navigation: Step {index}")

        root.after(40, lambda: move_step(index + 1))

    move_step(1)


tk.Button(
    root,
    text="START AUTONOMOUS ROBOT",
    command=start_navigation,
    font=("Arial", 12)
).pack(pady=12)

root.mainloop()
      
