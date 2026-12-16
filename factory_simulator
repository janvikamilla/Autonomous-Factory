
import tkinter as tk

root = tk.Tk()
root.title("Autonomous Factory - Robot Controller")
root.geometry("750x550")
root.resizable(False, False)

canvas = tk.Canvas(
    root, width=750, height=430,
    bg="#263238"
)
canvas.pack()

# Factory boundaries
canvas.create_rectangle(
    20, 20, 730, 410,
    outline="white", width=3
)

# Obstacles
obstacles = [
    canvas.create_rectangle(180, 100, 250, 170, fill="red"),
    canvas.create_rectangle(350, 220, 430, 290, fill="red"),
    canvas.create_rectangle(520, 80, 590, 150, fill="red")
]

# Delivery destination
goal = canvas.create_rectangle(
    650, 330, 700, 380,
    fill="green"
)

canvas.create_text(
    675, 355, text="GOAL", fill="white"
)

# Robot
robot = canvas.create_rectangle(
    50, 50, 90, 90,
    fill="cyan", outline="white", width=2
)

battery = 100
started = False
finished = False

status = tk.Label(
    root, text="Press START to activate robot",
    font=("Arial", 13)
)
status.pack(pady=8)

battery_label = tk.Label(
    root, text="Battery: 100%",
    font=("Arial", 12)
)
battery_label.pack()

def start_robot():
    global started

    if not finished:
        started = True
        status.config(text="Robot Active - Use Arrow Keys")
        root.focus_set()

def move_robot(dx, dy):
    global battery, finished

    if not started or finished:
        return

    if battery <= 0:
        status.config(text="BATTERY EMPTY!")
        return

    x1, y1, x2, y2 = canvas.coords(robot)

    nx1 = x1 + dx
    ny1 = y1 + dy
    nx2 = x2 + dx
    ny2 = y2 + dy

    # Boundary detection
    if nx1 < 20 or ny1 < 20 or nx2 > 730 or ny2 > 410:
        status.config(text="Factory boundary detected!")
        return

    # Obstacle detection
    for obstacle in obstacles:
        ox1, oy1, ox2, oy2 = canvas.coords(obstacle)

        if (nx1 < ox2 and nx2 > ox1 and
            ny1 < oy2 and ny2 > oy1):
            status.config(text="OBSTACLE! Movement blocked.")
            return

    canvas.move(robot, dx, dy)
    battery -= 1

    battery_label.config(text=f"Battery: {battery}%")

    # Delivery detection
    if canvas.coords(robot)[2] >= 650 and \
       canvas.coords(robot)[3] >= 330 and \
       canvas.coords(robot)[1] <= 380:
        finished = True
        status.config(text="DELIVERY SUCCESSFUL!")

    elif battery == 0:
        status.config(text="BATTERY EMPTY!")

    else:
        status.config(text="Robot Moving...")

def up(event):
    move_robot(0, -10)

def down(event):
    move_robot(0, 10)

def left(event):
    move_robot(-10, 0)

def right(event):
    move_robot(10, 0)

root.bind("<Up>", up)
root.bind("<Down>", down)
root.bind("<Left>", left)
root.bind("<Right>", right)

tk.Button(
    root, text="START ROBOT",
    command=start_robot,
    font=("Arial", 12)
).pack(pady=10)

root.mainloop()
