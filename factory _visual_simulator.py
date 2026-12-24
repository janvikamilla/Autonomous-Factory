
import tkinter as tk

CELL = 55
ROWS = 10
COLS = 10

OBSTACLES = {
    (2, 2), (2, 3), (2, 4),
    (4, 5), (5, 5), (6, 5),
    (7, 2), (7, 3)
}


class FactorySimulator:

    def __init__(self, root):
        self.root = root
        self.root.title("Autonomous Factory Simulator")

        self.robot = [1, 1]
        self.battery = 100

        self.charging = (0, 0)
        self.storage = (0, 9)
        self.production = (9, 9)

        self.canvas = tk.Canvas(
            root,
            width=COLS * CELL,
            height=ROWS * CELL,
            bg="white"
        )
        self.canvas.pack(padx=10, pady=10)

        self.status = tk.Label(
            root,
            text="Robot Ready | Battery: 100%",
            font=("Arial", 12, "bold")
        )
        self.status.pack(pady=5)

        controls = tk.Frame(root)
        controls.pack(pady=10)

        buttons = [
            ("UP", 0, -1, 0),
            ("LEFT", -1, 0, 1),
            ("DOWN", 0, 1, 2),
            ("RIGHT", 1, 0, 3)
        ]

        for name, dx, dy, column in buttons:
            tk.Button(
                controls,
                text=name,
                width=8,
                command=lambda x=dx, y=dy: self.move(x, y)
            ).grid(row=column // 2, column=column % 2, padx=4, pady=4)

        tk.Button(
            root,
            text="CHARGE ROBOT",
            command=self.charge
        ).pack(pady=5)

        self.draw_factory()

    def draw_factory(self):
        self.canvas.delete("all")

        for row in range(ROWS):
            for col in range(COLS):

                x1 = col * CELL
                y1 = row * CELL
                x2 = x1 + CELL
                y2 = y1 + CELL

                color = "white"

                if (row, col) in OBSTACLES:
                    color = "gray"

                elif (row, col) == self.charging:
                    color = "lightgreen"

                elif (row, col) == self.storage:
                    color = "lightblue"

                elif (row, col) == self.production:
                    color = "orange"

                self.canvas.create_rectangle(
                    x1, y1, x2, y2,
                    fill=color,
                    outline="black"
                )

                if (row, col) == self.charging:
                    symbol = "CH"

                elif (row, col) == self.storage:
                    symbol = "ST"

                elif (row, col) == self.production:
                    symbol = "PR"

                elif (row, col) in OBSTACLES:
                    symbol = "X"

                else:
                    symbol = ""

                self.canvas.create_text(
                    x1 + CELL // 2,
                    y1 + CELL // 2,
                    text=symbol,
                    font=("Arial", 10, "bold")
                )

        row, col = self.robot

        self.canvas.create_oval(
            col * CELL + 8,
            row * CELL + 8,
            col * CELL + CELL - 8,
            row * CELL + CELL - 8,
            fill="red",
            outline="black",
            width=2
        )

        self.canvas.create_text(
            col * CELL + CELL // 2,
            row * CELL + CELL // 2,
            text="R",
            fill="white",
            font=("Arial", 12, "bold")
        )

        self.status.config(
            text=f"Robot Position: {self.robot} | Battery: {self.battery}%"
        )

    def move(self, dx, dy):
        new_row = self.robot[0] + dy
        new_col = self.robot[1] + dx

        new_position = (new_row, new_col)

        if not (0 <= new_row < ROWS and 0 <= new_col < COLS):
            self.status.config(text="Warning: Factory boundary reached!")
            return

        if new_position in OBSTACLES:
            self.status.config(text="Obstacle detected! Movement blocked.")
            return

        if self.battery <= 0:
            self.status.config(text="Battery empty! Go to charging station.")
            return

        self.robot = [new_row, new_col]
        self.battery = max(0, self.battery - 2)

        self.draw_factory()

    def charge(self):
        if tuple(self.robot) == self.charging:
            self.battery = 100
            self.draw_factory()
            self.status.config(text="Robot fully charged!")
        else:
            self.status.config(text="Move robot to CH station first.")


if __name__ == "__main__":
    root = tk.Tk()
    app = FactorySimulator(root)
    root.mainloop()
    
