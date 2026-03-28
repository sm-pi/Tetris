# grid.py
import pygame
from settings import *

class Grid:
    def __init__(self):
        # 0 = empty space
        self.cells = [[0 for _ in range(COLS)] for _ in range(ROWS)]
        
        # Our temporary test block
        self.cells[19][4] = 1 
        self.cells[19][5] = 1
        self.cells[18][4] = 1
        self.cells[18][5] = 1 

    def draw(self, screen):
        # Fill background
        screen.fill(BLACK)
        
        # Draw the blocks based on the array
        for row in range(ROWS):
            for col in range(COLS):
                if self.cells[row][col] != 0:
                    x = col * BLOCK_SIZE
                    y = row * BLOCK_SIZE
                    rect = pygame.Rect(x, y, BLOCK_SIZE, BLOCK_SIZE)
                    pygame.draw.rect(screen, CYAN, rect)
                    
        # Draw the grid lines
        for x in range(0, SCREEN_WIDTH, BLOCK_SIZE):
            pygame.draw.line(screen, GRID_COLOR, (x, 0), (x, SCREEN_HEIGHT))
        for y in range(0, SCREEN_HEIGHT, BLOCK_SIZE):
            pygame.draw.line(screen, GRID_COLOR, (0, y), (SCREEN_WIDTH, y))