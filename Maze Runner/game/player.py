# game/player.py
import time
import pygame
from config import TILE_SIZE, PLAYER1_COLOR

class Player:
    def __init__(self, x, y, color=PLAYER1_COLOR, name="P"):
        self.x = x
        self.y = y
        self.anim_progress = 0
        self.color = color
        self.name = name
        self.score = 0
        self.reached_goal = False
        self.finish_time = None        # When they reached goal
    
    def update(self):
        if self.anim_progress < 1:
            self.anim_progress += 0.1
            # Calculate render position between current and target

    def calculate_final_score(self):
        if self.reached_goal:
            time_taken = self.finish_time - self.start_time
            self.final_score = (self.score * 10) - (time_taken * 5)

    def move(self, dx, dy, maze):
        if self.reached_goal:
            return
        nx, ny = self.x + dx, self.y + dy
        if maze.is_walkable(nx, ny):
            self.x, self.y = nx, ny
            maze.check_point(self)
            if maze.check_goal(self):
                self.reached_goal = True

    def draw(self, screen):
        pygame.draw.rect(
            screen, self.color,
            (self.x * TILE_SIZE, self.y * TILE_SIZE, TILE_SIZE, TILE_SIZE)
        )