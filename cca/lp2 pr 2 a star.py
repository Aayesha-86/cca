# A* Search Algorithm Example (Grid Pathfinding)

class Node:
    def __init__(self, parent, position):
        self.parent = parent
        self.position = position
        self.g = 0  # Cost from start
        self.h = 0  # Heuristic
        self.f = 0  # Total cost


def astar(grid, start, goal):
    open_list = []
    closed_list = []

    start_node = Node(None, start)
    goal_node = Node(None, goal)

    open_list.append(start_node)

    while open_list:

        # Choose lowest f-cost node
        current = min(open_list, key=lambda node: node.f)
        open_list.remove(current)

        closed_list.append(current)

        if current.position == goal_node.position:
            path = []

            while current:
                path.append(current.position)
                current = current.parent

            return path[::-1]  # reverse path

        x, y = current.position

        moves = [(0, 1), (0, -1), (1, 0), (-1, 0)]  # right, left, down, up

        for move in moves:
            nx, ny = x + move[0], y + move[1]

            # Check boundaries
            if nx < 0 or ny < 0 or nx >= len(grid) or ny >= len(grid[0]):
                continue

            # Check if blocked (1 = obstacle)
            if grid[nx][ny] == 1:
                continue

            child = Node(current, (nx, ny))

            if child in closed_list:
                continue

            child.g = current.g + 1
            child.h = abs(nx - goal_node.position[0]) + abs(ny - goal_node.position[1])  # Manhattan
            child.f = child.g + child.h

            # If better path not found earlier
            if any(open_node.position == child.position and open_node.g <= child.g
                   for open_node in open_list):
                continue

            open_list.append(child)

    return None


# ---------------------------
# TESTING GRID
# ---------------------------

grid = [
    [0, 0, 0, 0, 0],
    [0, 1, 1, 1, 0],  # 1 = obstacle
    [0, 0, 0, 0, 0],
]

start = (0, 0)  # Top-left corner
goal = (2, 4)   # Bottom-right corner

path = astar(grid, start, goal)

print("Shortest Path Found by A*:")
print(path)