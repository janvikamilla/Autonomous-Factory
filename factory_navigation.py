
# AUTONOMOUS FACTORY
# A* Pathfinding Navigation System

import heapq

from factory_config import GRID_ROWS, GRID_COLUMNS
from factory_map import OBSTACLES


def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def get_neighbors(position):
    row, col = position

    directions = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1)
    ]

    neighbors = []

    for dr, dc in directions:
        new_row = row + dr
        new_col = col + dc

        if (
            0 <= new_row < GRID_ROWS
            and 0 <= new_col < GRID_COLUMNS
            and (new_row, new_col) not in OBSTACLES
        ):
            neighbors.append((new_row, new_col))

    return neighbors


def reconstruct_path(came_from, current):
    path = [current]

    while current in came_from:
        current = came_from[current]
        path.append(current)

    return path[::-1]


def find_path(start, goal):
    if start == goal:
        return [start]

    if start in OBSTACLES or goal in OBSTACLES:
        return None

    open_list = []
    counter = 0

    heapq.heappush(
        open_list,
        (heuristic(start, goal), counter, start)
    )

    came_from = {}
    g_score = {start: 0}

    while open_list:
        _, _, current = heapq.heappop(open_list)

        if current == goal:
            return reconstruct_path(came_from, current)

        for neighbor in get_neighbors(current):
            tentative_g = g_score[current] + 1

            if tentative_g < g_score.get(neighbor, float("inf")):
                came_from[neighbor] = current
                g_score[neighbor] = tentative_g

                f_score = tentative_g + heuristic(neighbor, goal)

                counter += 1

                heapq.heappush(
                    open_list,
                    (f_score, counter, neighbor)
                )

    return None


if __name__ == "__main__":
    start = (1, 1)
    goal = (9, 9)

    path = find_path(start, goal)

    print("\n===== FACTORY NAVIGATION =====")
    print("Start:", start)
    print("Destination:", goal)

    if path:
        print("Route:", path)
        print("Total movements:", len(path) - 1)
    else:
        print("No valid route found.")
      
