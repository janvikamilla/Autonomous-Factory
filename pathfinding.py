
grid = [
    ["S", ".", ".", "#", "."],
    ["#", "#", ".", "#", "."],
    [".", ".", ".", ".", "."],
    [".", "#", "#", "#", "."],
    [".", ".", ".", ".", "G"]
]

start = (0, 0)
goal = (4, 4)

queue = [(start, [start])]
visited = [start]

while queue:
    position, path = queue.pop(0)

    if position == goal:
        print("Path Found!")
        print("Route:", path)
        print("Steps:", len(path) - 1)
        break

    row, col = position

    moves = [
        (row - 1, col),
        (row + 1, col),
        (row, col - 1),
        (row, col + 1)
    ]

    for r, c in moves:
        if 0 <= r < 5 and 0 <= c < 5:
            next_position = (r, c)

            if grid[r][c] != "#" and next_position not in visited:
                visited.append(next_position)
                queue.append((next_position, path + [next_position]))

else:
    print("No path available!")

print("\nPathfinding completed!")
