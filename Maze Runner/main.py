# main.py

import pygame
from config import SCREEN_WIDTH, SCREEN_HEIGHT, BG_COLOR, FPS
from game.game_manager import GameManager, MODE_PVAI, MODE_PVP


def main():
    pygame.init()
    mode_input = input("Select mode: (1) Player vs Player, (2) Player vs AI: ")
    if mode_input == "1":
        game_mode = MODE_PVP
    elif mode_input == "2":
        game_mode = MODE_PVAI
    else:
        print("Invalid input, defaulting to PvP mode.")
        game_mode = MODE_PVP
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Maze Runner")
    clock = pygame.time.Clock()

    manager = GameManager(screen, mode=game_mode)
    running = True

    while running:
        screen.fill(BG_COLOR)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            manager.handle_input(event)

        manager.update()
        manager.draw()
        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()

if __name__ == "__main__":
    main()
