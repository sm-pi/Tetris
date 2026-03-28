# main.py
import pygame
import sys
from settings import *
from grid import Grid
from pieces import Piece

# --- HELPER FUNCTIONS FOR LOGIC ---
def valid_space(piece, grid):
    shape = piece.get_shape()
    for row in range(4):
        for col in range(4):
            if shape[row][col] == 1:
                grid_x = piece.x + col
                grid_y = piece.y + row
                
                if grid_x < 0 or grid_x >= COLS or grid_y >= ROWS:
                    return False
                if grid_y >= 0 and grid.cells[grid_y][grid_x] != 0:
                    return False
    return True

def lock_piece(piece, grid):
    shape = piece.get_shape()
    for row in range(4):
        for col in range(4):
            if shape[row][col] == 1:
                grid.cells[piece.y + row][piece.x + col] = 1 

def check_ceiling(grid):
    for col in range(COLS):
        if grid.cells[0][col] != 0: 
            return True
    return False

# --- ENGINE SETUP ---
pygame.init()
pygame.font.init() 

# 1. We added a new, smaller font for the restart instructions
font = pygame.font.SysFont('Arial', 24) 
game_over_font = pygame.font.SysFont('Arial', 40, bold=True)
restart_font = pygame.font.SysFont('Arial', 20)

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Graphics Project: Tetris")

clock = pygame.time.Clock()
game_grid = Grid()
current_piece = Piece(3, 0)

fall_time = 0
fall_speed = 500 

score = 0
game_over = False 

# --- MAIN GAME LOOP ---
while True:
    fall_time += clock.get_rawtime()
    clock.tick()
    
    # --- 1. GRAVITY & LOCKING ---
    if not game_over and fall_time >= fall_speed:
        current_piece.y += 1
        
        if not valid_space(current_piece, game_grid):
            current_piece.y -= 1 
            lock_piece(current_piece, game_grid) 
            
            lines_cleared = game_grid.clear_lines() 
            
            if lines_cleared == 1: score += 100
            elif lines_cleared == 2: score += 300
            elif lines_cleared == 3: score += 500
            elif lines_cleared >= 4: score += 800
            
            if check_ceiling(game_grid):
                game_over = True
            else:
                current_piece = Piece(3, 0) 
                
        fall_time = 0

    # --- 2. CONTROLS ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
            
        if event.type == pygame.KEYDOWN:
            # NEW CODE: If the game is over, listen for the Spacebar to restart
            if game_over:
                if event.key == pygame.K_SPACE:
                    # Reset everything back to the starting state!
                    game_grid = Grid() # This instantly clears the whole board
                    current_piece = Piece(3, 0)
                    score = 0
                    fall_time = 0
                    game_over = False 
            
            # If the game is NOT over, normal controls apply
            elif not game_over:
                if event.key == pygame.K_LEFT:
                    current_piece.x -= 1
                    if not valid_space(current_piece, game_grid): current_piece.x += 1
                        
                if event.key == pygame.K_RIGHT:
                    current_piece.x += 1
                    if not valid_space(current_piece, game_grid): current_piece.x -= 1
                        
                if event.key == pygame.K_DOWN:
                    current_piece.y += 1
                    if not valid_space(current_piece, game_grid): current_piece.y -= 1
                        
                if event.key == pygame.K_UP:
                    current_piece.rotation_index += 1
                    if not valid_space(current_piece, game_grid): current_piece.rotation_index -= 1

    # --- 3. GRAPHICS RENDERING ---
    game_grid.draw(screen)
    
    if not game_over:
        shape = current_piece.get_shape()
        for row in range(4):
            for col in range(4):
                if shape[row][col] == 1:
                    x = (current_piece.x + col) * BLOCK_SIZE
                    y = (current_piece.y + row) * BLOCK_SIZE
                    rect = pygame.Rect(x, y, BLOCK_SIZE, BLOCK_SIZE)
                    pygame.draw.rect(screen, current_piece.color, rect)
                    
    score_text = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(score_text, (10, 10)) 
    
    # 2. We updated the Game Over screen to include the restart prompt
    if game_over:
        over_text = game_over_font.render("GAME OVER", True, (255, 50, 50))
        restart_text = restart_font.render("Press SPACE to Restart", True, (200, 200, 200))
        
        text_x = (SCREEN_WIDTH // 2) - (over_text.get_width() // 2)
        text_y = (SCREEN_HEIGHT // 2) - (over_text.get_height() // 2)
        
        screen.blit(over_text, (text_x, text_y))
        # Draw the restart text slightly below the Game Over text
        screen.blit(restart_text, ((SCREEN_WIDTH // 2) - (restart_text.get_width() // 2), text_y + 50))
                
    pygame.display.flip()