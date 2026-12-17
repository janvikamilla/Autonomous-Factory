🏭 Autonomous Factory

Multi-Robot Autonomous Factory Simulation

A robotics and automation project focused on developing a simulated smart factory where multiple autonomous robots perform tasks, navigate through obstacles, manage battery levels, and coordinate factory operations.

🚀 Project Overview

Autonomous-Factory combines C and Python to explore the core concepts of autonomous robotics and intelligent factory automation.

The project is being developed as a modular simulation, with separate components for robot control, navigation, task management, scheduling, and battery monitoring.

✨ Key Features

- Multi-Robot System: Simulates multiple robots operating in a shared factory environment.
- A Pathfinding:* Finds navigation paths while avoiding obstacles.
- Robot Control: Handles robot movement and status.
- Factory Mapping: Represents the factory floor using a grid-based map.
- Task Management: Creates, prioritizes, assigns, and tracks factory tasks.
- Intelligent Scheduling: Assigns pending tasks to available robots.
- Battery Management: Monitors battery levels and charging states.
- Factory Simulation: Builds the foundation for an integrated autonomous factory environment.

🛠️ Technologies Used

Technology| Purpose
C| Robot control and low-level logic
Python| Simulation and automation logic
Git & GitHub| Version control and project development
A* Algorithm| Autonomous pathfinding

📂 Project Modules

The repository contains modular components such as:

- "factory_config.py" — Factory configuration
- "factory_map.py" — Factory grid and obstacles
- "factory_navigation.py" — A* navigation
- "robot_controller.py" — Robot movement and control
- "battery_manager.py" — Battery monitoring
- "task_manager.py" — Factory task management
- "factory_scheduler.py" — Task assignment and scheduling
- "robot_engine.c" — C-based robot control engine
- "robot_bridge.c" — C and Python integration groundwork

Additional modules explore robot coordination, warehouse management, obstacle detection, navigation, and simulation.

⚙️ Project Development

The project is being developed step by step:

1. Factory environment and configuration
2. Robot movement and navigation
3. Battery monitoring and management
4. Task creation and assignment
5. Multi-robot scheduling and coordination
6. Integrated factory simulation
7. Graphical visualization and improvements

▶️ Running Python Modules

Make sure Python 3 is installed.

Run an individual module from the repository folder:

python task_manager.py

For the C robot engine, compile using GCC:

gcc robot_engine.c -o robot_engine

Run it:

./robot_engine

On Windows PowerShell:

.\robot_engine.exe

🎯 Project Objective

The objective is to develop a modular autonomous factory simulation that demonstrates important Robotics and Automation concepts, including autonomous navigation, multi-robot coordination, intelligent scheduling, and automated task execution.

📌 Current Status

Under Development

This is an evolving educational simulation and prototype. Features are being developed and integrated progressively.

👩‍💻 Author

Janvi Kamilla

Robotics and Automation Engineering

GitHub: "@janvikamilla" (https://github.com/janvikamilla)

---

⭐ If you find this project interesting, feel free to explore the repository!
