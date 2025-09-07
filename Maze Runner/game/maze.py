# game/maze.py (Phase 2.2 with dynamic obstacles)

import pygame
from config import TILE_SIZE, WALL_COLOR, POINT_COLOR, GOAL_COLOR

class Maze:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.grid = [[0] * width for _ in range(height)]
        self.dynamic_obstacles = []
        self.generate_simple_maze()

    def generate_simple_maze(self):
        # Borders
        for x in range(self.width):
            self.grid[0][x] = 1
            self.grid[self.height - 1][x] = 1
        for y in range(self.height):
            self.grid[y][0] = 1
            self.grid[y][self.width - 1] = 1

        # Static internal obstacles
        obstacles = [
            (3, 2), (4, 2), (5, 2),
            (7, 3), (7, 4), (7, 5),
            (2, 6), (3, 6), (4, 6),
            (10, 2), (10, 3), (10, 4),
            (8, 8), (9, 8), (10, 8),
            (5, 10), (6, 10), (7, 10),
            (12, 5), (12, 6), (12, 7),
            (6, 2), (8, 2), (9, 2),
            (3, 8), (4, 8), (5, 8),
            (11, 6), (11, 7), (11, 8),
            (2, 10), (3, 10), (4, 10),
            (9, 12), (10, 12), (11, 12),
            (6, 13), (7, 13), (8, 13),
            (5, 4), (6, 4), (8, 4),
            (13, 9), (13, 10), (13, 11),
            (1, 12), (2, 12), (3, 12),
        ]
        for (x, y) in obstacles:
            self.grid[y][x] = 1

        # Collectible Points (10 total)
        points = [
            (2, 2), (3, 7), (4, 6), (10, 10), (12, 8),  # existing 5
            (6, 3), (8, 6), (2, 9), (11, 11), (7, 12)   # new 5
        ]
        for (x, y) in points:
            self.grid[y][x] = 2

        # Goal
        self.grid[self.height - 2][self.width - 2] = 3

    def is_walkable(self, x, y):
        # Player cannot step on walls or dynamic obstacles
        for obs in self.dynamic_obstacles:
            if (x, y) == obs.get_position():
                return False
        return (
            0 <= x < self.width and
            0 <= y < self.height and
            self.grid[y][x] != 1
        )

    def check_point(self, player):
        if self.grid[player.y][player.x] == 2:
            player.score += 10
            self.grid[player.y][player.x] = 0

    def check_goal(self, player):
        return self.grid[player.y][player.x] == 3

    def update(self):
        # Move dynamic obstacles each frame
        for obs in self.dynamic_obstacles:
            obs.update(self)

    def draw(self, screen):
        for y in range(self.height):
            for x in range(self.width):
                tile = self.grid[y][x]
                if tile == 1:
                    pygame.draw.rect(screen, WALL_COLOR,
                                     (x * TILE_SIZE, y * TILE_SIZE, TILE_SIZE, TILE_SIZE))
                elif tile == 2:
                    pygame.draw.circle(screen, POINT_COLOR,
                                       (x * TILE_SIZE + TILE_SIZE // 2, y * TILE_SIZE + TILE_SIZE // 2), TILE_SIZE // 4)
                elif tile == 3:
                    pygame.draw.rect(screen, GOAL_COLOR,
                                     (x * TILE_SIZE, y * TILE_SIZE, TILE_SIZE, TILE_SIZE))

        # Draw dynamic obstacles
        for obs in self.dynamic_obstacles:
            obs.draw(screen)



# Checking for solvibility
from collections import deque

def is_solvable(grid, start, goal):
    """Check if a path exists from start to goal."""
    height = len(grid)
    width = len(grid[0])
    visited = [[False] * width for _ in range(height)]
    q = deque([start])
    visited[start[1]][start[0]] = True

    moves = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    while q:
        x, y = q.popleft()
        if (x, y) == goal:
            return True
        for dx, dy in moves:
            nx, ny = x + dx, y + dy
            if 0 <= nx < width and 0 <= ny < height:
                if not visited[ny][nx] and grid[ny][nx] != 1:
                    visited[ny][nx] = True
                    q.append((nx, ny))
    return False
