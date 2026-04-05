# settings.py

BLOCK_SIZE = 30  
COLS = 10
ROWS = 20

# We split the screen into the Game Area and the Sidebar
GAME_WIDTH = COLS * BLOCK_SIZE      # 300 pixels wide
SIDEBAR_WIDTH = 250                 # 250 pixels wide for the text
SCREEN_WIDTH = GAME_WIDTH + SIDEBAR_WIDTH # 550 pixels total
SCREEN_HEIGHT = ROWS * BLOCK_SIZE   # 600 pixels tall

BLACK = (0, 0, 0)
GRID_COLOR = (40, 40, 40)
CYAN = (0, 255, 255)