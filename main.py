# main.py
import pygame
import sys
from settings import *
from grid import Grid

pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Graphics Project: Tetris Matrix")

# Create our grid object
game_grid = Grid()

# The Main Loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
    
    # Tell the grid to draw itself onto the screen
    game_grid.draw(screen)
    
    pygame.display.flip()