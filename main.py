# main.py
import pygame
import sys
import json
import os
from settings import *
from grid import Grid
from pieces import Piece

# --- PERSISTENT DATA FUNCTIONS ---
def load_high_scores():
    if not os.path.exists("scores.json"):
        return []
    with open("scores.json", "r") as file:
        try:
            return json.load(file)
        except json.JSONDecodeError:
            return []

def save_high_score(name, new_score):
    scores = load_high_scores()
    # Add the new score as a dictionary pairing the name and score
    scores.append({"name": name, "score": new_score})
    
    # Sort the list based on the "score" value, highest to lowest
    scores.sort(key=lambda x: x["score"], reverse=True) 
    scores = scores[:5] # Keep only top 5      
    
    with open("scores.json", "w") as file:
        json.dump(scores, file)

# --- HELPER FUNCTIONS ---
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

font = pygame.font.SysFont('Arial', 24) 
title_font = pygame.font.SysFont('Arial', 50, bold=True)
menu_font = pygame.font.SysFont('Arial', 20)
sidebar_font = pygame.font.SysFont('Arial', 18, bold=True)
list_font = pygame.font.SysFont('Arial', 16) # Smaller font for the leaderboard names

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Graphics Project: Tetris")

clock = pygame.time.Clock()
game_grid = Grid()
current_piece = Piece(3, 0)
fall_time = 0
fall_speed = 500 
score = 0

# --- NEW LOGIN VARIABLES ---
game_state = "LOGIN" # Game now starts on the login screen!
user_text = ""       # Stores what the user is currently typing
active_username = "" # Locks in the name when they press Enter

top_scores = load_high_scores()

# --- MAIN GAME LOOP ---
while True:
    fall_time += clock.get_rawtime()
    clock.tick()
    
    # --- A. EVENT HANDLING ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
            
        if event.type == pygame.KEYDOWN:
            
            # --- LOGIN CONTROLS (Custom Typing Engine) ---
            if game_state == "LOGIN":
                if event.key == pygame.K_RETURN and len(user_text) > 0:
                    active_username = user_text # Lock in the name
                    game_state = "MENU"         # Move to the main menu
                elif event.key == pygame.K_BACKSPACE:
                    user_text = user_text[:-1]  # Delete the last character
                else:
                    # Limit the name to 10 characters so it fits on the sidebar
                    if len(user_text) < 10 and event.unicode.isprintable():
                        user_text += event.unicode
                        
            # --- MENU CONTROLS ---
            elif game_state == "MENU" or game_state == "GAME_OVER":
                if event.key == pygame.K_SPACE:
                    game_grid = Grid()
                    current_piece = Piece(3, 0)
                    score = 0
                    fall_speed = 500 
                    fall_time = 0
                    game_state = "PLAYING"
            
            # --- GAMEPLAY CONTROLS ---
            elif game_state == "PLAYING":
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

    # --- B. GRAVITY LOGIC ---
    if game_state == "PLAYING" and fall_time >= fall_speed:
        current_piece.y += 1
        
        if not valid_space(current_piece, game_grid):
            current_piece.y -= 1 
            lock_piece(current_piece, game_grid) 
            
            lines_cleared = game_grid.clear_lines() 
            
            if lines_cleared > 0:
                score += (lines_cleared * 10)
                fall_speed = max(100, 500 - (score * 2)) 
            
            if check_ceiling(game_grid):
                game_state = "GAME_OVER"
                # Save the score attached to the active username!
                save_high_score(active_username, score) 
                top_scores = load_high_scores() 
            else:
                current_piece = Piece(3, 0) 
                
        fall_time = 0

    # --- C. GRAPHICS RENDERING ---
    screen.fill(BLACK) 
    
    # 1. THE LOGIN SCREEN
    if game_state == "LOGIN":
        title = title_font.render("WELCOME TO TETRIS", True, CYAN)
        prompt = menu_font.render("Enter Your Username:", True, (200, 200, 200))
        
        # Render the text the user is actively typing, plus a blinking cursor effect
        input_surface = title_font.render(user_text + "_", True, (255, 255, 255))
        
        instruction = menu_font.render("Press ENTER to start", True, (100, 100, 100))
        
        screen.blit(title, (SCREEN_WIDTH // 2 - title.get_width() // 2, 150))
        screen.blit(prompt, (SCREEN_WIDTH // 2 - prompt.get_width() // 2, 280))
        screen.blit(input_surface, (SCREEN_WIDTH // 2 - input_surface.get_width() // 2, 330))
        screen.blit(instruction, (SCREEN_WIDTH // 2 - instruction.get_width() // 2, 450))

    # 2. THE MAIN GAME & SIDEBAR
    elif game_state == "PLAYING" or game_state == "GAME_OVER":
        game_grid.draw(screen)
        
        if game_state == "PLAYING":
            shape = current_piece.get_shape()
            for row in range(4):
                for col in range(4):
                    if shape[row][col] == 1:
                        x = (current_piece.x + col) * BLOCK_SIZE
                        y = (current_piece.y + row) * BLOCK_SIZE
                        rect = pygame.Rect(x, y, BLOCK_SIZE, BLOCK_SIZE)
                        pygame.draw.rect(screen, current_piece.color, rect)
        
        # --- DRAW THE SIDEBAR ---
        pygame.draw.line(screen, (100, 100, 100), (GAME_WIDTH, 0), (GAME_WIDTH, SCREEN_HEIGHT), 2)
        
        user_label = sidebar_font.render("PLAYER", True, CYAN)
        user_name = font.render(active_username, True, (255, 255, 255))
        screen.blit(user_label, (GAME_WIDTH + 20, 30))
        screen.blit(user_name, (GAME_WIDTH + 20, 55))
        
        score_label = sidebar_font.render("SCORE", True, CYAN)
        score_num = title_font.render(str(score), True, (255, 255, 255))
        screen.blit(score_label, (GAME_WIDTH + 20, 120))
        screen.blit(score_num, (GAME_WIDTH + 20, 145))
        
        board_label = sidebar_font.render("TOP 5 SCORES", True, (255, 215, 0)) 
        screen.blit(board_label, (GAME_WIDTH + 20, 260))
        
        # Render the updated dictionary data dynamically
        for i, data in enumerate(top_scores):
            # Formats it like: "1. Sazzad - 500"
            list_text = list_font.render(f"{i + 1}. {data['name']} - {data['score']}", True, (200, 200, 200))
            screen.blit(list_text, (GAME_WIDTH + 20, 300 + (i * 35)))

        if game_state == "GAME_OVER":
            over_text = title_font.render("GAME OVER", True, (255, 50, 50))
            restart_text = menu_font.render("Press SPACE to Restart", True, (200, 200, 200))
            screen.blit(over_text, (GAME_WIDTH // 2 - over_text.get_width() // 2, 250))
            screen.blit(restart_text, (GAME_WIDTH // 2 - restart_text.get_width() // 2, 320))
            
    # 3. THE MENU SCREEN
    elif game_state == "MENU":
        title = title_font.render("TETRIS", True, CYAN)
        play_text = menu_font.render(f"Welcome, {active_username}! Press SPACE to Play", True, (255, 255, 255))
        screen.blit(title, (SCREEN_WIDTH // 2 - title.get_width() // 2, 200))
        screen.blit(play_text, (SCREEN_WIDTH // 2 - play_text.get_width() // 2, 300))

    pygame.display.flip()