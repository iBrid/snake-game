# Enhanced Snake Game (Pygame)

A modern take on the classic Snake game using `pygame`, featuring wall-wrapping and toggleable obstacles!

## Features

- 🎮 Classic snake gameplay with modern twists
- 🌀 Wall-wrapping (snake appears on opposite side when crossing borders)
- 🚧 Toggleable random obstacles
- 📊 Score tracking
- ⏸️ Pause functionality

## Requirements

- Python 3.8+
- pygame

Install dependencies (PowerShell):

```powershell
python -m pip install -r requirements.txt
```

## Run

Open your terminal (in VS Code: Terminal → New Terminal) and run:

```powershell
python snake_game.py
```

## Controls

- Arrow keys or WASD: Move the snake
- O: Toggle obstacles on/off
- P: Pause/resume game
- R: Restart (after game over)
- ESC or close window: Quit

## Game Mechanics

- **Wall Wrapping**: Snake wraps around screen edges instead of dying
- **Obstacles**: 
  - Purple blocks that appear randomly
  - 8 obstacles generate at game start
  - Hitting an obstacle ends the game
  - Can be toggled on/off during gameplay with 'O' key
- **Scoring**: Each food item eaten increases score by 1

## Customization

You can tweak these values in `snake_game.py`:
- `CELL_SIZE`: Size of each grid cell
- `COLUMNS`, `ROWS`: Game grid dimensions
- `FPS`: Game speed
- `NUM_OBSTACLES`: Number of obstacles generated

Enjoy! Pull requests and improvements welcome.
