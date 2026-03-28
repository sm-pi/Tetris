# main.py
import pygame
import sys
from settings import *
from grid import Grid
from pieces import Piece

# --- HELPER FUNCTIONS FOR LOGIC ---
def valid_space(piece, grid):
    """Checks if the piece is in a valid position (inside walls, above floor, not hitting other blocks)"""
    shape = piece.get_shape()
    for row in range(4):
        for col in range(4):
            if shape[row][col] == 1:
                # Calculate actual grid coordinates
                grid_x = piece.x + col
                grid_y = piece.y + row
                
                # 1. Wall and Floor Check
                if grid_x < 0 or grid_x >= COLS or grid_y >= ROWS:
                    return False
                
                # 2. Pile Check (Did it hit a locked block?)
                if grid_y >= 0 and grid.cells[grid_y][grid_x] != 0:
                    return False
    return True

def lock_piece(piece, grid):
    """Saves the piece into the spreadsheet when it hits the bottom"""
    shape = piece.get_shape()
    for row in range(4):
        for col in range(4):
            if shape[row][col] == 1:
                # Change the 0 to a 1 in our 2D array to lock it forever
                grid.cells[piece.y + row][piece.x + col] = 1 

# --- ENGINE SETUP ---
pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Graphics Project: Tetris")

clock = pygame.time.Clock()
game_grid = Grid()
current_piece = Piece(3, 0)

fall_time = 0
fall_speed = 500 

# --- MAIN GAME LOOP ---
while True:
    fall_time += clock.get_rawtime()
    clock.tick()
    
    # --- 1. GRAVITY & LOCKING ---
    if fall_time >= fall_speed:
        current_piece.y += 1
        # If gravity pushes it into the floor or a locked block...
        if not valid_space(current_piece, game_grid):
            current_piece.y -= 1 # Push it back up
            lock_piece(current_piece, game_grid) # Lock it into the grid
            current_piece = Piece(3, 0) # Spawn a brand new piece at the top
        fall_time = 0

    # --- 2. CONTROLS ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
            
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                current_piece.x -= 1
                if not valid_space(current_piece, game_grid):
                    current_piece.x += 1 # Revert if it hits the left wall
                    
            if event.key == pygame.K_RIGHT:
                current_piece.x += 1
                if not valid_space(current_piece, game_grid):
                    current_piece.x -= 1 # Revert if it hits the right wall
                    
            if event.key == pygame.K_DOWN:
                current_piece.y += 1
                if not valid_space(current_piece, game_grid):
                    current_piece.y -= 1 # Revert if it hits the floor
                    
            if event.key == pygame.K_UP:
                current_piece.rotation_index += 1
                if not valid_space(current_piece, game_grid):
                    current_piece.rotation_index -= 1 # Cancel the rotation if there's no room

    # --- 3. GRAPHICS RENDERING ---
    game_grid.draw(screen)
    
    shape = current_piece.get_shape()
    for row in range(4):
        for col in range(4):
            if shape[row][col] == 1:
                x = (current_piece.x + col) * BLOCK_SIZE
                y = (current_piece.y + row) * BLOCK_SIZE
                rect = pygame.Rect(x, y, BLOCK_SIZE, BLOCK_SIZE)
                pygame.draw.rect(screen, current_piece.color, rect)
                
    pygame.display.flip()