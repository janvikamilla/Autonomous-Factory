
# AUTONOMOUS FACTORY
# Factory Map and Layout System

from factory_config import (
    GRID_ROWS,
    GRID_COLUMNS,
    CHARGING_STATION,
    PACKAGING_STATION,
    STORAGE_STATION
)

OBSTACLES = [
    (2, 2), (2, 3), (2, 4),
    (4, 5), (5, 5), (6, 5),
    (7, 2), (7, 3)
]

ROBOT_POSITIONS = {
    "ROBO-01": (1, 1),
    "ROBO-02": (1, 8),
    "ROBO-03": (8, 1)
}


def create_factory_map():
    grid = [
        ["." for _ in range(GRID_COLUMNS)]
        for _ in range(GRID_ROWS)
    ]

    for row, col in OBSTACLES:
        grid[row][col] = "#"

    cr, cc = CHARGING_STATION
    pr, pc = PACKAGING_STATION
    sr, sc = STORAGE_STATION

    grid[cr][cc] = "C"
    grid[pr][pc] = "P"
    grid[sr][sc] = "S"

    for robot_id, position in ROBOT_POSITIONS.items():
        row, col = position
        grid[row][col] = robot_id[-1]

    return grid


def display_factory_map():
    grid = create_factory_map()

    print("\n===== AUTONOMOUS FACTORY MAP =====")
    print("Legend: . Empty | # Obstacle")
    print("C Charging | P Packaging | S Storage")
    print("1, 2, 3 = Robots\n")

    print("   " + " ".join(str(i) for i in range(GRID_COLUMNS)))

    for index, row in enumerate(grid):
        print(f"{index:2} " + " ".join(row))


if __name__ == "__main__":
    display_factory_map()
  
