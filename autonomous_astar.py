
import tkinter as tk
import heapq

# AUTONOMOUS FACTORY - A* PATHFINDING

CELL = 50
ROWS = 10
COLS = 12

START = (1, 1)
GOAL = (10, 8)

OBSTACLES = {
    (3, 2), (3, 3), (3, 4),
    (6, 5), (7, 5), (8, 5),
    (9, 2), (9, 3),
    (5, 7), (5, 8)
}

robot = START
battery = 100
path = []
moving = False

root = tk.Tk()
root.title("Autonomous Factory - A* Navigation")
root.geometry("700x650")
root.configure(bg="#17202A")

title = tk.Label(
    root,
    text="AUTONOMOUS ROBOT NAVIGATION",
    font=("Arial", 17, "bold"),
    fg="white",
    bg="#17202A"
)
title.pack(pady=12)

canvas = tk.Canvas(
    root,
    width=COLS * CELL,
    height=ROWS * CELL,
    bg="white"
)
canvas.pack(pady=10)

info = tk.Label(
    root,
    text="Battery: 100% | Position: (1, 1)",
    font=("Arial", 12, "bold"),
    fg="lime",
    bg="#17202A"
)
info.pack(pady=5)

status = tk.Label(
    root,
    text="Ready to navigate",
    font=("Arial", 12),
    fg="cyan",
    bg="#17202A"
)
status.pack(pady=5)


def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def find_path(start, goal):
    queue = []
    heapq.heappush(queue, (0, start))

    came_from = {}
    cost = {start: 0}

    while queue:
        current = heapq.heappop(queue)[1]

        if current == goal:
            result = [current]

            while current in came_from:
                current = came_from[current]
                result.append(current)

            return result[::-1]

        x, y = current

        neighbors = [
            (x + 1, y),
            (x - 1, y),
            (x, y + 1),
            (x, y - 1)
        ]

        for nxt in neighbors:
            nx, ny = nxt

            if not (0 <= nx < COLS and 0 <= ny < ROWS):
                continue

            if nxt in OBSTACLES:
                continue

            new_cost = cost[current] + 1

            if nxt not in cost or new_cost < cost[nxt]:
                cost[nxt] = new_cost
                priority = new_cost + heuristic(nxt, goal)

                heapq.heappush(queue, (priority, nxt))
                came_from[nxt] = current

    return None


def draw_factory():
    canvas.delete("all")

    # Draw grid
    for row in range(ROWS):
        for col in range(COLS):
            x1 = col * CELL
            y1 = row * CELL

            canvas.create_rectangle(
                x1, y1,
                x1 + CELL, y1 + CELL,
                outline="#ABB2B9"
            )

    # Draw obstacles
    for x, y in OBSTACLES:
        canvas.create_rectangle(
            x * CELL, y * CELL,
            (x + 1) * CELL, (y + 1) * CELL,
            fill="#C0392B"
        )

    # Draw calculated route
    for x, y in path:
        canvas.create_rectangle(
            x * CELL + 12,
            y * CELL + 12,
            (x + 1) * CELL - 12,
            (y + 1) * CELL - 12,
            fill="#AED6F1",
            outline=""
        )

    # Starting point
    canvas.create_rectangle(
        START[0] * CELL,
        START[1] * CELL,
        (START[0] + 1) * CELL,
        (START[1] + 1) * CELL,
        fill="#27AE60"
    )

    # Destination
    canvas.create_rectangle(
        GOAL[0] * CELL,
        GOAL[1] * CELL,
        (GOAL[0] + 1) * CELL,
        (GOAL[1] + 1) * CELL,
        fill="#2980B9"
    )

    # Robot
    x, y = robot

    canvas.create_oval(
        x * CELL + 8,
        y * CELL + 8,
        (x + 1) * CELL - 8,
        (y + 1) * CELL - 8,
        fill="#F1C40F",
        outline="black",
        width=2
    )

    canvas.create_text(
        x * CELL + 25,
        y * CELL + 25,
        text="R",
        font=("Arial", 14, "bold")
    )


def update_dashboard():
    info.config(
        text=f"Battery: {battery}% | Position: {robot}"
    )
    draw_factory()


def animate():
    global robot, battery, moving

    if len(path) <= 1:
        moving = False
        status.config(text="Destination reached! Delivery complete.")
        return

    if battery < 5:
        moving = False
        status.config(text="Low battery! Robot stopped.")
        return

    path.pop(0)
    robot = path[0]
    battery -= 5

    update_dashboard()

    if robot == GOAL:
        moving = False
        status.config(text="Destination reached! Delivery complete.")
        return

    root.after(500, animate)


def start_navigation():
    global path, moving

    if moving:
        return

    path = find_path(robot, GOAL)

    if path is None:
        status.config(text="No possible route found!")
        return

    if len(path) <= 1:
        status.config(text="Robot is already at destination!")
        return

    moving = True

    status.config(
        text=f"A* found a route of {len(path) - 1} steps!"
    )

    animate()


def reset():
    global robot, battery, path, moving

    if moving:
        status.config(text="Wait for navigation to stop first!")
        return

    robot = START
    battery = 100
    path = []

    status.config(text="Factory reset. Ready!")
    update_dashboard()


buttons = tk.Frame(root, bg="#17202A")
buttons.pack(pady=12)

tk.Button(
    buttons,
    text="START AUTONOMOUS NAVIGATION",
    command=start_navigation,
    bg="#229954",
    fg="white",
    font=("Arial", 11, "bold"),
    padx=10,
    pady=8
).pack(pady=5)

tk.Button(
    buttons,
    text="RESET FACTORY",
    command=reset,
    bg="#C0392B",
    fg="white",
    font=("Arial", 11, "bold"),
    padx=10,
    pady=8
).pack(pady=5)

draw_factory()
root.mainloop()
      
