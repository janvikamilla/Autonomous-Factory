
import tkinter as tk
import subprocess

# Start C robot engine
robot = subprocess.Popen(
    ["robot_bridge.exe"],
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    text=True,
    bufsize=1
)

position = 0
battery = 100

root = tk.Tk()
root.title("Autonomous Factory - Robot Dashboard")
root.geometry("500x450")
root.configure(bg="#17202A")

title = tk.Label(
    root,
    text="AUTONOMOUS ROBOT CONTROL",
    font=("Arial", 17, "bold"),
    fg="white",
    bg="#17202A"
)
title.pack(pady=20)

position_label = tk.Label(
    root, text="Position: 0",
    font=("Arial", 14),
    fg="cyan", bg="#17202A"
)
position_label.pack(pady=10)

battery_label = tk.Label(
    root, text="Battery: 100%",
    font=("Arial", 14),
    fg="lime", bg="#17202A"
)
battery_label.pack(pady=10)

status_label = tk.Label(
    root, text="Status: READY",
    font=("Arial", 12),
    fg="white", bg="#17202A"
)
status_label.pack(pady=10)


def send_command(command):
    global position, battery

    try:
        robot.stdin.write(command + "\n")
        robot.stdin.flush()

        response = robot.stdout.readline().strip()
        parts = response.split("|")

        if len(parts) == 3:
            position = int(parts[1])
            battery = int(parts[2])

            position_label.config(
                text=f"Position: {position}"
            )
            battery_label.config(
                text=f"Battery: {battery}%"
            )

            if battery <= 20:
                status_label.config(
                    text="Status: LOW BATTERY",
                    fg="orange"
                )
            else:
                status_label.config(
                    text="Status: READY",
                    fg="lime"
                )

        else:
            status_label.config(
                text=response.replace("_", " "),
                fg="orange"
            )

    except (BrokenPipeError, OSError):
        status_label.config(
            text="C ENGINE DISCONNECTED",
            fg="red"
        )


def shutdown():
    try:
        robot.stdin.write("EXIT\n")
        robot.stdin.flush()
        robot.wait(timeout=2)
    except Exception:
        robot.kill()

    root.destroy()


button_style = {
    "font": ("Arial", 12, "bold"),
    "width": 15,
    "height": 2,
    "bg": "#2874A6",
    "fg": "white"
}

tk.Button(
    root, text="MOVE FORWARD",
    command=lambda: send_command("FORWARD"),
    **button_style
).pack(pady=8)

tk.Button(
    root, text="MOVE BACKWARD",
    command=lambda: send_command("BACKWARD"),
    **button_style
).pack(pady=8)

tk.Button(
    root, text="CHARGE ROBOT",
    command=lambda: send_command("CHARGE"),
    bg="#229954", fg="white",
    font=("Arial", 12, "bold"),
    width=15, height=2
).pack(pady=8)

tk.Button(
    root, text="EXIT",
    command=shutdown,
    bg="#C0392B", fg="white",
    font=("Arial", 12, "bold"),
    width=15
).pack(pady=8)

root.protocol("WM_DELETE_WINDOW", shutdown)
root.mainloop()
