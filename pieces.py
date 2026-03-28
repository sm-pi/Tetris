# pieces.py
import random
from settings import *

# 1. The Hardcoded Rotation Arrays
# 1 = block, 0 = empty space. 
# We use a 4x4 grid so every rotation revolves around the same center point perfectly.
SHAPES = {
    'T': [
        [[0,1,0,0], [1,1,1,0], [0,0,0,0], [0,0,0,0]],
        [[0,1,0,0], [0,1,1,0], [0,1,0,0], [0,0,0,0]],
        [[0,0,0,0], [1,1,1,0], [0,1,0,0], [0,0,0,0]],
        [[0,1,0,0], [1,1,0,0], [0,1,0,0], [0,0,0,0]]
    ],
    'O': [
        [[0,1,1,0], [0,1,1,0], [0,0,0,0], [0,0,0,0]] # 'O' never changes when rotated
    ],
    'I': [
        [[0,0,0,0], [1,1,1,1], [0,0,0,0], [0,0,0,0]],
        [[0,1,0,0], [0,1,0,0], [0,1,0,0], [0,1,0,0]]
    ],
    'L': [
        [[0,0,1,0], [1,1,1,0], [0,0,0,0], [0,0,0,0]],
        [[0,1,0,0], [0,1,0,0], [0,1,1,0], [0,0,0,0]],
        [[0,0,0,0], [1,1,1,0], [1,0,0,0], [0,0,0,0]],
        [[1,1,0,0], [0,1,0,0], [0,1,0,0], [0,0,0,0]]
    ]
}

# 2. Shape Colors
COLORS = {
    'T': (128, 0, 128), # Purple
    'O': (255, 255, 0), # Yellow
    'I': (0, 255, 255), # Cyan
    'L': (255, 165, 0)  # Orange
}

# 3. The Piece Object
class Piece:
    def __init__(self, x, y):
        self.x = x # Grid column position
        self.y = y # Grid row position
        
        # Pick a random shape blueprint
        self.type = random.choice(list(SHAPES.keys()))
        self.rotations = SHAPES[self.type]
        self.rotation_index = 0
        self.color = COLORS[self.type]

    def get_shape(self):
        # This returns the specific 4x4 array for our current rotation state
        return self.rotations[self.rotation_index % len(self.rotations)]