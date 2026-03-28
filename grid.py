# grid.py
import pygame
from settings import *

class Grid:
    def __init__(self):
        # 0 = empty space
        self.cells = [[0 for _ in range(COLS)] for _ in range(ROWS)]
        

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
        

    """def clear_lines(self):
        lines_cleared = 0
        # We loop backwards from the bottom row (19) to the top row (0)
        for row in range(ROWS - 1, -1, -1):
            # If there are no 0s in this row, it means it is completely full of blocks!
            if 0 not in self.cells[row]:
                # Delete the full row
                del self.cells[row]
                # Insert a brand new empty row at the very top (index 0)
                self.cells.insert(0, [0 for _ in range(COLS)])
                
                lines_cleared += 1
                # Since we shifted everything down, we need to check this exact row index again 
                # on the next loop iteration, so we artificially add 1 to our counter (Python handles this implicitly in while loops, but for a for loop it's fine as we are iterating backwards and modifying the list above our current index).
                # Actually, a safer way in Python so we don't skip rows when modifying a list we iterate over:
                
        return lines_cleared"""""
    
    def clear_lines(self):
        lines_cleared = 0
        row = ROWS - 1 # Start at the bottom
        while row >= 0:
            if 0 not in self.cells[row]: # If the row is full
                del self.cells[row] # Delete it
                self.cells.insert(0, [0 for _ in range(COLS)]) # Add empty row at top
                lines_cleared += 1
                # Notice we DO NOT subtract 1 from 'row' here!
                # A new row just dropped into this exact index, so we check it again.
            else:
                row -= 1 # Only move up if we didn't clear a line
                
        return lines_cleared