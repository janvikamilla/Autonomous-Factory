
import tkinter as tk
from collections import deque

ROWS = 10
COLS = 10
CELL = 55

OBSTACLES = {
    (2, 2), (2, 3), (2, 4),
    (4, 5), (5, 5), (6, 5),
    (7, 2), (7, 3)
}


class MultiRobotSimulator:

    def __init__(self, root):
        self.root = root
        self.root.title("Multi-Robot Autonomous Factory")

        self.robots = {
            "R1": {"position": (1, 1), "goal": (9, 9)},
            "R2": {"position": (1, 8), "goal": (0, 9)},
            "R3": {"position": (8, 1), "goal": (0, 0)}
        }

        self.running = False

        self.canvas = tk.Canvas(
            root,
            width=COLS * CELL,
            height=ROWS * CELL,
            bg="white"
        )
        self.canvas.pack(padx=10, pady=10)

        tk.Button(
            root,
            text="START ALL ROBOTS",
            command=self.start,
            bg="lightgreen"
        ).pack(pady=5)

        tk.Button(
            root,
            text="PAUSE",
            command=self.pause
        ).pack(pady=5)

        self.status = tk.Label(
            root,
            text="Three robots ready",
            font=("Arial", 11, "bold")
        )
        self.status.pack(pady=5)

        self.draw_factory()

    def find_path(self, start, goal, occupied):

        queue = deque([[start]])
        visited = {start}

        directions = [
            (0, 1), (0, -1),
            (1, 0), (-1, 0)
        ]

        while queue:
            path = queue.popleft()
            current = path[-1]

            if current == goal:
                return path

            for dr, dc in directions:
                next_cell = (
                    current[0] + dr,
                    current[1] + dc
                )

                if not (
                    0 <= next_cell[0] < ROWS
                    and 0 <= next_cell[1] < COLS
                ):
                    continue

                if next_cell in OBSTACLES:
                    continue

                if next_cell in occupied and next_cell != goal:
                    continue

                if next_cell not in visited:
                    visited.add(next_cell)
                    queue.append(path + [next_cell])

        return None

    def start(self):
        if not self.running:
            self.running = True
            self.move_robots()

    def pause(self):
        self.running = False
        self.status.config(text="Simulation paused")

    def move_robots(self):

        if not self.running:
            return

        occupied = {
            data["position"]
            for data in self.robots.values()
        }

        completed = 0
        moved = 0

        for robot_id, data in self.robots.items():

            current = data["position"]
            goal = data["goal"]

            if current == goal:
                completed += 1
                continue

            occupied.remove(current)

            path = self.find_path(
                current,
                goal,
                occupied
            )

            if path and len(path) > 1:
                next_position = path[1]

                data["position"] = next_position
                occupied.add(next_position)
                moved += 1

            else:
                occupied.add(current)

        self.draw_factory()

        if completed == len(self.robots):
            self.running = False
            self.status.config(text="All robots reached their destinations!")
            return

        if moved == 0:
            self.running = False
            self.status.config(text="Robots blocked. Check routes.")
            return

        self.status.config(
            text=f"Robots moving | Completed: {completed}/3"
        )

        self.root.after(400, self.move_robots)

    def draw_factory(self):

        self.canvas.delete("all")

        for row in range(ROWS):
            for col in range(COLS):

                cell = (row, col)

                color = "white"

                if cell in OBSTACLES:
                    color = "gray"

                self.canvas.create_rectangle(
                    col * CELL,
                    row * CELL,
                    (col + 1) * CELL,
                    (row + 1) * CELL,
                    fill=color,
                    outline="black"
                )

        colors = ["red", "blue", "green"]

        for (robot_id, data), color in zip(
            self.robots.items(), colors
        ):

            row, col = data["position"]
            gr, gc = data["goal"]

            self.canvas.create_rectangle(
                gc * CELL + 5,
                gr * CELL + 5,
                (gc + 1) * CELL - 5,
                (gr + 1) * CELL - 5,
                outline=color,
                width=2
            )

            self.canvas.create_oval(
                col * CELL + 8,
                row * CELL + 8,
                (col + 1) * CELL - 8,
                (row + 1) * CELL - 8,
                fill=color
            )

            self.canvas.create_text(
                col * CELL + CELL // 2,
                row * CELL + CELL // 2,
                text=robot_id,
                fill="white",
                font=("Arial", 9, "bold")
            )


if __name__ == "__main__":

    root = tk.Tk()
    app = MultiRobotSimulator(root)
    root.mainloop()
