
import tkinter as tk
import heapq

CELL = 50
ROWS = 10
COLS = 12

OBSTACLES = {
    (3, 2), (3, 3), (3, 4),
    (6, 5), (7, 5), (8, 5),
    (9, 2), (9, 3),
    (5, 7), (5, 8)
}

robots = [
    {
        "name": "ROBO-01",
        "position": (1, 1),
        "goal": (10, 8),
        "color": "#F1C40F",
        "path": []
    },
    {
        "name": "ROBO-02",
        "position": (10, 1),
        "goal": (1, 8),
        "color": "#00BCD4",
        "path": []
    }
]

root = tk.Tk()
root.title("Autonomous Factory - Multi Robot System")
root.geometry("750x680")
root.configure(bg="#17202A")

canvas = tk.Canvas(
    root,
    width=COLS * CELL,
    height=ROWS * CELL,
    bg="white"
)
canvas.pack(pady=15)

status = tk.Label(
    root,
    text="Ready for multi-robot navigation",
    font=("Arial", 12, "bold"),
    fg="cyan",
    bg="#17202A"
)
status.pack(pady=8)


def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def find_path(start, goal, blocked):
    queue = [(0, start)]
    came_from = {}
    cost = {start: 0}

    while queue:
        current = heapq.heappop(queue)[1]

        if current == goal:
            path = [current]

            while current in came_from:
                current = came_from[current]
                path.append(current)

            return path[::-1]

        x, y = current

        for nxt in [
            (x + 1, y), (x - 1, y),
            (x, y + 1), (x, y - 1)
        ]:
            nx, ny = nxt

            if not (0 <= nx < COLS and 0 <= ny < ROWS):
                continue

            if nxt in OBSTACLES or nxt in blocked:
                continue

            new_cost = cost[current] + 1

            if nxt not in cost or new_cost < cost[nxt]:
                cost[nxt] = new_cost
                priority = new_cost + heuristic(nxt, goal)
                heapq.heappush(queue, (priority, nxt))
                came_from[nxt] = current

    return None


def draw():
    canvas.delete("all")

    for y in range(ROWS):
        for x in range(COLS):
            canvas.create_rectangle(
                x * CELL, y * CELL,
                (x + 1) * CELL, (y + 1) * CELL,
                outline="#ABB2B9"
            )

    for x, y in OBSTACLES:
        canvas.create_rectangle(
            x * CELL, y * CELL,
            (x + 1) * CELL, (y + 1) * CELL,
            fill="#C0392B"
        )

    for robot in robots:
        gx, gy = robot["goal"]

        canvas.create_rectangle(
            gx * CELL, gy * CELL,
            (gx + 1) * CELL, (gy + 1) * CELL,
            fill="#27AE60"
        )

        for x, y in robot["path"]:
            canvas.create_rectangle(
                x * CELL + 18, y * CELL + 18,
                (x + 1) * CELL - 18,
                (y + 1) * CELL - 18,
                fill=robot["color"],
                outline=""
            )

    for robot in robots:
        x, y = robot["position"]

        canvas.create_oval(
            x * CELL + 7, y * CELL + 7,
            (x + 1) * CELL - 7,
            (y + 1) * CELL - 7,
            fill=robot["color"],
            outline="black",
            width=2
        )

        canvas.create_text(
            x * CELL + 25,
            y * CELL + 25,
            text=robot["name"][-1],
            font=("Arial", 13, "bold")
        )


def start_simulation():
    # Plan routes while avoiding the other robot's current cell.
    planned = []

    for robot in robots:
        blocked = {
            other["position"]
            for other in robots
            if other is not robot
        }

        route = find_path(
            robot["position"],
            robot["goal"],
            blocked
        )

        if route is None:
            status.config(
                text=f"No route available for {robot['name']}!"
            )
            return

        planned.append(route)

    for robot, route in zip(robots, planned):
        robot["path"] = route[1:]

    status.config(text="Multi-robot navigation started!")
    draw()
    root.after(500, move_robots)


def move_robots():
    proposals = []

    for robot in robots:
        if robot["path"]:
            proposals.append(robot["path"][0])
        else:
            proposals.append(robot["position"])

    # Prevent two robots entering the same cell.
    if proposals[0] == proposals[1]:
        status.config(text="Collision risk! Both robots stopped.")
        return

    # Prevent robots swapping positions in one time step.
    if (
        proposals[0] == robots[1]["position"]
        and proposals[1] == robots[0]["position"]
    ):
        status.config(text="Head-on collision risk! Both stopped.")
        return

    for robot in robots:
        if robot["path"]:
            robot["position"] = robot["path"].pop(0)

    draw()

    if all(
        robot["position"] == robot["goal"]
        for robot in robots
    ):
        status.config(text="Both robots reached their destinations!")
        return

    root.after(500, move_robots)


def reset():
    for robot in robots:
        robot["path"] = []

    robots[0]["position"] = (1, 1)
    robots[1]["position"] = (10, 1)

    status.config(text="Factory reset!")
    draw()


tk.Button(
    root,
    text="START MULTI-ROBOT NAVIGATION",
    command=start_simulation,
    bg="#229954",
    fg="white",
    font=("Arial", 11, "bold"),
    padx=12,
    pady=8
).pack(pady=5)

tk.Button(
    root,
    text="RESET",
    command=reset,
    bg="#C0392B",
    fg="white",
    font=("Arial", 11, "bold"),
    padx=15,
    pady=7
).pack(pady=5)

draw()
root.mainloop()
