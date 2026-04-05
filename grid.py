# grid.py
import pygame
from settings import *

class Grid:
    def __init__(self):
        self.cells = [[0 for _ in range(COLS)] for _ in range(ROWS)]

    def clear_lines(self):
        lines_cleared = 0
        row = ROWS - 1 
        while row >= 0:
            if 0 not in self.cells[row]: 
                del self.cells[row] 
                self.cells.insert(0, [0 for _ in range(COLS)]) 
                lines_cleared += 1 
            else:
                row -= 1 
        return lines_cleared 

    def draw(self, screen):
        screen.fill(BLACK)
        
        for row in range(ROWS):
            for col in range(COLS):
                if self.cells[row][col] != 0:
                    x = col * BLOCK_SIZE
                    y = row * BLOCK_SIZE
                    rect = pygame.Rect(x, y, BLOCK_SIZE, BLOCK_SIZE)
                    pygame.draw.rect(screen, CYAN, rect)
                    
        # Stop drawing the vertical lines at GAME_WIDTH instead of SCREEN_WIDTH
        for x in range(0, GAME_WIDTH + 1, BLOCK_SIZE):
            pygame.draw.line(screen, GRID_COLOR, (x, 0), (x, SCREEN_HEIGHT))
        for y in range(0, SCREEN_HEIGHT, BLOCK_SIZE):
            pygame.draw.line(screen, GRID_COLOR, (0, y), (GAME_WIDTH, y))
