
import tkinter as tk

from factory_visual_simulator import FactorySimulator
from factory_navigation import find_path


class AutonomousFactorySimulator(FactorySimulator):

    def __init__(self, root):
        super().__init__(root)

        self.root.title("Autonomous Factory - A* Navigation")

        self.route = []
        self.navigation_active = False

        tk.Button(
            root,
            text="AUTONOMOUS NAVIGATION",
            command=self.start_navigation,
            bg="lightgreen",
            font=("Arial", 11, "bold")
        ).pack(pady=8)

    def start_navigation(self):

        if self.navigation_active:
            return

        start = tuple(self.robot)
        destination = self.production

        self.route = find_path(start, destination)

        if not self.route:
            self.status.config(text="No available route!")
            return

        self.navigation_active = True

        self.status.config(
            text=f"A* route found: {len(self.route) - 1} steps"
        )

        self.root.after(500, self.follow_path)

    def follow_path(self):

        if not self.navigation_active:
            return

        if not self.route or len(self.route) == 1:
            self.navigation_active = False
            self.status.config(text="Production station reached!")
            return

        if self.battery < 2:
            self.navigation_active = False
            self.status.config(text="Low battery! Navigation stopped.")
            return

        current = self.route[0]
        next_position = self.route[1]

        dx = next_position[1] - current[1]
        dy = next_position[0] - current[0]

        self.move(dx, dy)

        if tuple(self.robot) != next_position:
            self.navigation_active = False
            return

        self.route.pop(0)

        self.root.after(500, self.follow_path)


if __name__ == "__main__":

    root = tk.Tk()
    app = AutonomousFactorySimulator(root)
    root.mainloop()
    
