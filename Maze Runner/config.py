# config.py

TILE_SIZE = 40
GRID_WIDTH = 15
GRID_HEIGHT = 15

# Colors
WALL_COLOR = (100, 100, 100)
PLAYER_COLOR = (0, 0, 255)
POINT_COLOR = (255, 255, 0)      # Yellow for points
GOAL_COLOR = (255, 255, 255)     # White for goal
BG_COLOR = (0, 0, 0)

# Screen and frame settings
SCREEN_WIDTH = GRID_WIDTH * TILE_SIZE
SCREEN_HEIGHT = GRID_HEIGHT * TILE_SIZE
FPS = 60

# Player colors
PLAYER1_COLOR = (0, 200, 255)   # cyan-ish
PLAYER2_COLOR = (255, 100, 0)   # orange-ish

# In config.py add:
POINT_VALUE = 10    # Score per point
TIME_PENALTY = 56  # Points lost per second