
import tkinter as tk

root = tk.Tk()
root.title("Smart Robot Battery Management")
root.geometry("700x400")

canvas = tk.Canvas(
    root, width=680, height=220,
    bg="#263238"
)
canvas.pack(pady=15)

# Factory track
canvas.create_line(50, 100, 620, 100,
                   fill="white", width=4)

# Charging station
canvas.create_rectangle(
    25, 65, 90, 135, fill="green"
)
canvas.create_text(
    57, 150, text="CHARGER", fill="white"
)

# Delivery destination
canvas.create_rectangle(
    590, 65, 650, 135, fill="orange"
)
canvas.create_text(
    620, 150, text="DELIVERY", fill="white"
)

# Robot
robot = canvas.create_oval(
    50, 75, 80, 105, fill="cyan"
)

battery = 100
position = 50
mode = "MOVING"
running = False

status = tk.Label(
    root, text="Robot Ready",
    font=("Arial", 14)
)
status.pack(pady=5)

battery_label = tk.Label(
    root, text="Battery: 100%",
    font=("Arial", 13)
)
battery_label.pack()


def update_robot():
    global battery, position, mode

    if not running:
        return

    if mode == "MOVING":
        if battery <= 30:
            mode = "RETURNING"
            status.config(text="Low battery! Returning to charger.")

        else:
            position += 5
            battery -= 2

    elif mode == "RETURNING":
        position -= 5
        battery -= 1

        if position <= 50:
            position = 50
            mode = "CHARGING"
            status.config(text="Charging station activated!")

    elif mode == "CHARGING":
        battery = min(100, battery + 5)

        if battery == 100:
            mode = "MOVING"
            status.config(text="Fully charged! Delivery resumed.")

    position = min(position, 620)

    canvas.coords(
        robot,
        position, 75, position + 30, 105
    )

    battery_label.config(
        text=f"Battery: {battery}%"
    )

    if position >= 620:
        status.config(text="DELIVERY COMPLETED!")
        return

    root.after(150, update_robot)


def start_robot():
    global running

    if not running:
        running = True
        status.config(text="Robot Mission Started!")
        update_robot()


tk.Button(
    root,
    text="START ROBOT",
    command=start_robot,
    font=("Arial", 12)
).pack(pady=12)

root.mainloop()
