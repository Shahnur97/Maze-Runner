# game/game_manager.py

import pygame
import time
from game.maze import Maze, is_solvable
from game.player import Player
from game.ai_player import AIPlayer
from config import GRID_WIDTH, GRID_HEIGHT, TILE_SIZE, PLAYER1_COLOR, PLAYER2_COLOR

MODE_PVP = "PvP"
MODE_PVAI = "PvAI"

class GameManager:
    def __init__(self, screen, mode=MODE_PVP):
        self.screen = screen
        self.mode = mode
        start_x, start_y = 1, 1
        self.maze = Maze(GRID_WIDTH, GRID_HEIGHT)
        self.player1 = Player(start_x, start_y, color=PLAYER1_COLOR, name="P1")
        
        # Game state variables
        self.game_start_time = time.time()
        self.game_end_time = None  # Will be set when game ends
        self.clock_running = True  # Controls whether the clock is ticking

        if self.mode == MODE_PVP:
            self.player2 = Player(start_x, start_y, color=PLAYER2_COLOR, name="P2")
        elif self.mode == MODE_PVAI:
            self.player2 = AIPlayer(start_x, start_y, color=PLAYER2_COLOR, name="AI")
        else:
            raise ValueError(f"Unknown game mode: {self.mode}")

        self.players = [self.player1, self.player2]
        self.font = pygame.font.SysFont(None, 32)
        self.big_font = pygame.font.SysFont(None, 56)
        self.winner_text = None
        self.game_over = False

        goal = (GRID_WIDTH - 2, GRID_HEIGHT - 2)
        ok1 = is_solvable(self.maze.grid, (self.player1.x, self.player1.y), goal)
        ok2 = is_solvable(self.maze.grid, (self.player2.x, self.player2.y), goal)
        if not (ok1 and ok2):
            print("⚠️ Maze may be unsolvable for one or both players. Adjust obstacles.")

    def get_current_time(self):
        """Returns elapsed time in seconds since game start"""
        if self.game_over and self.game_end_time is not None:
            return self.game_end_time - self.game_start_time
        return time.time() - self.game_start_time

    def handle_input(self, event):
        if event.type != pygame.KEYDOWN:
            return

        if event.key == pygame.K_r:
            print("🔄 Resetting game...")
            self.reset_round()
            return

        if self.game_over:
            return

        # Player 1 controls
        if event.key == pygame.K_UP:
            self.player1.move(0, -1, self.maze)
        elif event.key == pygame.K_DOWN:
            self.player1.move(0, 1, self.maze)
        elif event.key == pygame.K_LEFT:
            self.player1.move(-1, 0, self.maze)
        elif event.key == pygame.K_RIGHT:
            self.player1.move(1, 0, self.maze)

        # Player 2 controls (only in PvP mode)
        if self.mode == MODE_PVP:
            if event.key == pygame.K_w:
                self.player2.move(0, -1, self.maze)
            elif event.key == pygame.K_s:
                self.player2.move(0, 1, self.maze)
            elif event.key == pygame.K_a:
                self.player2.move(-1, 0, self.maze)
            elif event.key == pygame.K_d:
                self.player2.move(1, 0, self.maze)

    def update(self):
        if self.game_over:
            return

        current_time = time.time() - self.game_start_time  # Calculate current elapsed time

        # Update AI if in AI mode
        if self.mode == MODE_PVAI:
            self.player2.update(self.maze, self.player1)

        # Check goals and record times
        if self.player1.reached_goal and self.player1.finish_time is None:
            self.player1.finish_time = current_time  # Store elapsed time, not timestamp
            self.player1.final_score = self.calculate_final_score(self.player1)
            
        if self.player2.reached_goal and self.player2.finish_time is None:
            self.player2.finish_time = current_time  # Store elapsed time, not timestamp
            self.player2.final_score = self.calculate_final_score(self.player2)

        # End game when both finish
        if self.player1.reached_goal and self.player2.reached_goal:
            self.game_over = True
            self.determine_winner()

    def end_game(self):
        """Finalize game state and determine winner"""
        self.game_end_time = time.time()
        self.game_over = True
        self.determine_winner()

    def calculate_final_score(self, player):
        """Calculate score considering both points and time taken"""
        POINT_WEIGHT = 10    # Each point is worth 10
        TIME_PENALTY = 5   # Lose 2 points per second
        
        if player.finish_time is None:  # Shouldn't happen but safe guard
            return 0
            
        return (player.score * POINT_WEIGHT) - (player.finish_time * TIME_PENALTY)

    def determine_winner(self):
        """Determine winner based on final scores"""
        p1_score = getattr(self.player1, 'final_score', -float('inf'))
        p2_score = getattr(self.player2, 'final_score', -float('inf'))

        # Ensure scores are not None before formatting
        p1_score = p1_score if p1_score is not None else -float('inf')
        p2_score = p2_score if p2_score is not None else -float('inf')

        if p1_score > p2_score:
            winner = "P1"
        elif p2_score > p1_score:
            winner = "P2"
        else:
            winner = None

        # Render winner text
        if winner:
            display_score = max(p1_score, p2_score)
            self.winner_text = self.big_font.render(
                f"{winner} WINS! (Score: {display_score:.1f})", 
                True, 
                (255, 255, 255)
            )
        else:
            display_score = p1_score  # or p2_score, they're equal
            self.winner_text = self.big_font.render(
                f"DRAW! (Score: {display_score:.1f})", 
                True, 
                (255, 255, 255)
            )

    def draw(self):
        self.maze.draw(self.screen)
        
        for p in self.players:
            p.draw(self.screen)

        # HUD Display
        hud_y = 10
        current_time = time.time() - self.game_start_time
        
        # Player 1 status - simplified check
        p1_time = self.player1.finish_time if self.player1.reached_goal else current_time
        p1_text = self.font.render(f"P1: {self.player1.score} pts | Time: {p1_time:.1f}s", True, (255,255,255))
        
        # Player 2 status - simplified check
        p2_time = self.player2.finish_time if self.player2.reached_goal else current_time
        p2_text = self.font.render(f"P2: {self.player2.score} pts | Time: {p2_time:.1f}s", True, (255,255,255))
        
        self.screen.blit(p1_text, (10, hud_y))
        self.screen.blit(p2_text, (10, hud_y + 30))

        if self.winner_text:
            x = (GRID_WIDTH * TILE_SIZE) // 2 - self.winner_text.get_width() // 2
            y = (GRID_HEIGHT * TILE_SIZE) // 2 - self.winner_text.get_height() // 2
            self.screen.blit(self.winner_text, (x, y))
            
            tip = self.font.render("Press R to reset", True, (200, 200, 200))
            self.screen.blit(tip, (x, y + 60))

    def reset_round(self):
        print("🔄 Resetting round with brand new maze...")
        self.maze = Maze(GRID_WIDTH, GRID_HEIGHT)
        start_x, start_y = 1, 1
        self.player1 = Player(start_x, start_y, color=PLAYER1_COLOR, name="P1")
        
        if self.mode == MODE_PVP:
            self.player2 = Player(start_x, start_y, color=PLAYER2_COLOR, name="P2")
        elif self.mode == MODE_PVAI:
            self.player2 = AIPlayer(start_x, start_y, color=PLAYER2_COLOR, name="AI")
            
        self.players = [self.player1, self.player2]
        self.game_start_time = time.time()
        self.game_end_time = None
        self.game_over = False
        self.winner_text = None
        
        self.player1.score = 0
        self.player2.score = 0
        self.player1.reached_goal = False
        self.player2.reached_goal = False