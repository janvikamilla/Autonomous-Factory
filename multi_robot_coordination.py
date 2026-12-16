
import tkinter as tk
from collections import deque

root = tk.Tk()
root.title("Multi-Robot Factory")
root.geometry("750x500")

canvas = tk.Canvas(root, width=700, height=400, bg="#263238")
canvas.pack(pady=10)

CELL = 20
SIZE = 20

obstacles = {
    (x, y)
    for x in range(200, 301, CELL)
    for y in range(100, 201, CELL)
}

for x, y in obstacles:
    canvas.create_rectangle(
        x, y, x + CELL, y + CELL, fill="red"
    )

starts = [(40, 40), (40, 340)]
goals = [(640, 340), (640, 40)]

robots = [
    {"name": "ROBO-01", "pos": starts[0], "goal": goals[0],
     "color": "cyan", "path": [], "done": False},
    {"name": "ROBO-02", "pos": starts[1], "goal": goals[1],
     "color": "yellow", "path": [], "done": False}
]

for i, goal in enumerate(goals):
    x, y = goal
    canvas.create_rectangle(
        x, y, x + SIZE, y + SIZE,
        fill="green"
    )
    canvas.create_text(x + 10, y - 10, text=f"GOAL {i+1}",
                       fill="white")

shapes = []

for robot in robots:
    x, y = robot["pos"]
    shapes.append(canvas.create_rectangle(
        x, y, x + SIZE, y + SIZE,
        fill=robot["color"]
    ))


def find_path(start, goal):
    queue = deque([(start, [start])])
    visited = {start}

    while queue:
        pos, path = queue.popleft()

        if pos == goal:
            return path

        x, y = pos

        for next_pos in [
            (x + CELL, y),
            (x - CELL, y),
            (x, y + CELL),
            (x, y - CELL)
        ]:
            nx, ny = next_pos

            if not (20 <= nx <= 660 and 20 <= ny <= 360):
                continue

            if next_pos in obstacles or next_pos in visited:
                continue

            visited.add(next_pos)
            queue.append((next_pos, path + [next_pos]))

    return []


for robot in robots:
    robot["path"] = find_path(robot["pos"], robot["goal"])

status = tk.Label(root, text="Factory Ready!",
                  font=("Arial", 13))
status.pack()


def start_factory():
    if any(not robot["path"] for robot in robots):
        status.config(text="A robot has no available route!")
        return

    def update():
        occupied = {
            robot["pos"]: i
            for i, robot in enumerate(robots)
        }

        next_positions = [robot["pos"] for robot in robots]

        # Decide each robot's next move
        for i, robot in enumerate(robots):
            if robot["done"]:
                continue

            path = robot["path"]

            current_index = path.index(robot["pos"])

            if current_index + 1 < len(path):
                next_positions[i] = path[current_index + 1]

        # Prevent robots entering the same cell
        if next_positions[0] == next_positions[1]:
            next_positions[1] = robots[1]["pos"]

        # Prevent robots swapping positions
        if (next_positions[0] == robots[1]["pos"] and
                next_positions[1] == robots[0]["pos"]):
            next_positions[0] = robots[0]["pos"]
            next_positions[1] = robots[1]["pos"]

        # Move robots
        for i, robot in enumerate(robots):
            if not robot["done"]:
                robot["pos"] = next_positions[i]

                x, y = robot["pos"]
                canvas.coords(
                    shapes[i], x, y, x + SIZE, y + SIZE
                )

                if robot["pos"] == robot["goal"]:
                    robot["done"] = True

        if all(robot["done"] for robot in robots):
            status.config(text="ALL DELIVERY MISSIONS COMPLETED!")
            return

        status.config(
            text="ROBO-01: " +
            ("DONE" if robots[0]["done"] else "MOVING") +
            " | ROBO-02: " +
            ("DONE" if robots[1]["done"] else "MOVING")
        )

        root.after(100, update)

    update()


tk.Button(
    root,
    text="START FACTORY",
    command=start_factory,
    font=("Arial", 12)
).pack(pady=10)

root.mainloop()
          
