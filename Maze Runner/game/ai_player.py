#ai_player.py
import heapq
from game.player import Player

class AIPlayer(Player):
    def __init__(self, x, y, color=(255, 100, 0), name="AI"):
        super().__init__(x, y, color, name)
        self.path = []
        self.target = None
        self.move_counter = 0
        self.move_interval = 20 # move every 20 frames

    def update(self, maze, opponent):        
        if not self.path:
            goal = self.find_goal(maze)
            if goal:
                self.path = self.a_star(maze.grid, (self.x, self.y), goal)
                self.target = goal
        self.move_counter += 1
        if self.path and self.move_counter >= self.move_interval:
            next_x, next_y = self.path.pop(0)
            dx = next_x - self.x
            dy = next_y - self.y
            self.move(dx, dy, maze)
            self.move_counter = 0

    def find_goal(self, maze):
        # First check for yellow dots (assuming grid value == 2)
        points = []
        for y in range(maze.height):
            for x in range(maze.width):
                if maze.grid[y][x] == 2:  # yellow dot
                    points.append((x, y))

        if points:
            # Pick nearest dot by Manhattan distance
            points.sort(key=lambda p: abs(p[0] - self.x) + abs(p[1] - self.y))
            return points[0]

        # If no points left, go to the final goal (grid == 3)
        for y in range(maze.height):
            for x in range(maze.width):
                if maze.grid[y][x] == 3:
                    return (x, y)

        return None


    def a_star(self, grid, start, goal):
        # A* pathfinding implementation, returns list of steps from start to goal
        width = len(grid[0])
        height = len(grid)

        def heuristic(a, b):
            return abs(a[0] - b[0]) + abs(a[1] - b[1])  # Correct!

        open_set = []
        heapq.heappush(open_set, (0 + heuristic(start, goal), 0, start, [start]))  # (f, g, node, path)

        visited = set()

        while open_set:
            f, g, current, path = heapq.heappop(open_set)

            if current == goal:
                return path[1:]  # Exclude current position, return path steps

            if current in visited:
                continue
            visited.add(current)

            x, y = current
            for dx, dy in [(1,0), (-1,0), (0,1), (0,-1)]:
                nx, ny = x + dx, y + dy
                if 0 <= nx < width and 0 <= ny < height:
                    if grid[ny][nx] != 1 and (nx, ny) not in visited:
                        heapq.heappush(open_set, (g + 1 + heuristic((nx, ny), goal), g + 1, (nx, ny), path + [(nx, ny)]))

        return []  # No path found