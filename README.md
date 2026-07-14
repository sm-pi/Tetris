# Tetris

A classic Tetris clone built in Python with [pygame](https://www.pygame.org/).
Features a username login screen, increasing difficulty, and a persistent
top-5 leaderboard saved to disk.

## Features

- 🎮 Classic Tetris gameplay — move, rotate, and drop tetrominoes
- 👤 Username login screen (names up to 10 characters)
- 📈 Progressive difficulty — pieces fall faster as your score climbs
- 🏆 Persistent **Top 5** leaderboard stored in `scores.json`
- 🧱 Line-clear scoring (10 points per cleared line)
- 🖥️ Live sidebar showing player name, current score, and high scores

## Requirements

- Python 3.8+
- pygame

## Installation

```bash
# Clone the repository
git clone https://github.com/sm-pi/Tetris.git
cd Tetris

# (Optional) create a virtual environment
python -m venv venv
source venv/bin/activate      # On Windows: venv\Scripts\activate

# Install the dependency
pip install pygame
```

## How to Run

```bash
python main.py
```

On launch you'll be asked to enter a username. Type your name, press **Enter**,
then press **Space** to start playing.

## Controls

| Key            | Action                               |
| -------------- | ------------------------------------ |
| **← / →**      | Move piece left / right              |
| **↓**          | Soft drop (move down faster)         |
| **↑**          | Rotate piece                         |
| **Space**      | Start game / restart after Game Over |
| **Enter**      | Confirm username (login screen)      |
| **Backspace**  | Delete character (login screen)      |

## Scoring

- Each cleared line is worth **10 points**.
- Fall speed increases with your score, capping at the fastest tick, so the
  game gets harder the longer you survive.
- When the stack reaches the top, it's **Game Over** and your score is saved
  automatically to the leaderboard.

## Project Structure

```
Tetris/
├── main.py         # Game loop, states (login/menu/play/game over), rendering
├── grid.py         # Playing field, line clearing, drawing the grid
├── pieces.py       # Tetromino shapes, colors, and rotation logic
├── scoreboard.py   # Scoreboard / leaderboard helpers
├── settings.py     # Constants: dimensions, colors, grid size, block size
└── scores.json     # Persisted top-5 high scores
```

## License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.
