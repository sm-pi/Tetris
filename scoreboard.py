# scoreboard.py
import pygame
import sys
import json
import os

# --- SETUP ---
pygame.init()
pygame.font.init()

# We make this window smaller and taller, perfectly sized for a leaderboard
screen = pygame.display.set_mode((300, 500))
pygame.display.set_caption("External Screen: Telemetry")

title_font = pygame.font.SysFont('Arial', 35, bold=True)
score_font = pygame.font.SysFont('Arial', 60, bold=True)
list_font = pygame.font.SysFont('Arial', 24)

clock = pygame.time.Clock()

# --- DATA READERS ---
def get_live_score():
    """Safely reads the live score file. Returns 0 if it doesn't exist yet."""
    try:
        with open("live_score.json", "r") as f:
            data = json.load(f)
            return data.get("live", 0)
    except (FileNotFoundError, json.JSONDecodeError):
        return 0

def get_top_5():
    """Safely reads the high scores file."""
    try:
        with open("scores.json", "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return [0, 0, 0, 0, 0]

# --- MAIN RENDER LOOP ---
while True:
    # We only need this window to update 15 times a second, keeping it extremely lightweight
    clock.tick(15) 
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    screen.fill((20, 20, 25)) # Dark navy background
    
    # 1. Fetch the latest data from the hard drive
    current_score = get_live_score()
    top_scores = get_top_5()
    
    # 2. Draw Live Score
    live_title = title_font.render("LIVE SCORE", True, (0, 255, 255))
    screen.blit(live_title, (150 - live_title.get_width() // 2, 30))
    
    live_num = score_font.render(str(current_score), True, (255, 255, 255))
    screen.blit(live_num, (150 - live_num.get_width() // 2, 70))
    
    # Draw a divider line
    pygame.draw.line(screen, (100, 100, 100), (30, 160), (270, 160), 2)
    
    # 3. Draw Top 5 Leaderboard
    leader_title = title_font.render("TOP 5 ALL-TIME", True, (255, 215, 0))
    screen.blit(leader_title, (150 - leader_title.get_width() // 2, 190))
    
    for i, s in enumerate(top_scores):
        # Format it nicely: "1.   500"
        score_text = list_font.render(f"{i + 1}.      {s}", True, (200, 200, 200))
        screen.blit(score_text, (80, 250 + (i * 40)))

    pygame.display.flip()