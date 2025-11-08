"""
Enhanced Snake game with obstacles and wall-wrapping implemented with pygame.

Usage:
    python snake_game.py

Controls:
    Arrow keys or WASD to move
    P to pause
    R to restart after game over
    O to toggle obstacles (on/off)
    ESC or close window to quit
"""

import sys
import random
import pygame

# Game configuration
CELL_SIZE = 20
COLUMNS = 32  # window width in cells
ROWS = 24     # window height in cells
WINDOW_WIDTH = CELL_SIZE * COLUMNS
WINDOW_HEIGHT = CELL_SIZE * ROWS
FPS = 12
NUM_OBSTACLES = 8  # number of obstacles to generate

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 180, 0)
DARK_GREEN = (0, 120, 0)
RED = (220, 0, 0)
GRAY = (40, 40, 40)
YELLOW = (235, 200, 0)
PURPLE = (128, 0, 128)  # Color for obstacles

# Directions
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)


def random_position(occupied_positions):
    """Return a random position (x, y) not in occupied_positions."""
    while True:
        x = random.randrange(COLUMNS)
        y = random.randrange(ROWS)
        if (x, y) not in occupied_positions:
            return (x, y)

def generate_obstacles(snake, food):
    """Generate random obstacles avoiding snake and food positions."""
    obstacles = set()
    occupied = set(snake) | {food}
    
    for _ in range(NUM_OBSTACLES):
        pos = random_position(occupied | obstacles)
        obstacles.add(pos)
    
    return obstacles


def draw_grid(surface):
    for x in range(0, WINDOW_WIDTH, CELL_SIZE):
        pygame.draw.line(surface, GRAY, (x, 0), (x, WINDOW_HEIGHT))
    for y in range(0, WINDOW_HEIGHT, CELL_SIZE):
        pygame.draw.line(surface, GRAY, (0, y), (WINDOW_WIDTH, y))


def draw_cell(surface, position, color):
    x, y = position
    rect = pygame.Rect(x * CELL_SIZE + 1, y * CELL_SIZE + 1, CELL_SIZE - 2, CELL_SIZE - 2)
    pygame.draw.rect(surface, color, rect, border_radius=4)


def render_text(surface, text, size, color, pos):
    font = pygame.font.SysFont(None, size)
    img = font.render(text, True, color)
    surface.blit(img, pos)


def main():
    pygame.init()
    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption('Snake — Enhanced')
    clock = pygame.time.Clock()

    # Initialize game state
    snake = [(COLUMNS // 2, ROWS // 2), (COLUMNS // 2 - 1, ROWS // 2), (COLUMNS // 2 - 2, ROWS // 2)]
    direction = RIGHT
    pending_direction = RIGHT
    food = random_position(set(snake))
    obstacles = generate_obstacles(snake, food)
    score = 0
    paused = False
    game_over = False
    show_obstacles = True  # Toggle for obstacles

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_ESCAPE,):
                    pygame.quit()
                    sys.exit()
                if event.key in (pygame.K_UP, pygame.K_w):
                    pending_direction = UP
                elif event.key in (pygame.K_DOWN, pygame.K_s):
                    pending_direction = DOWN
                elif event.key in (pygame.K_LEFT, pygame.K_a):
                    pending_direction = LEFT
                elif event.key in (pygame.K_RIGHT, pygame.K_d):
                    pending_direction = RIGHT
                elif event.key in (pygame.K_p,):
                    paused = not paused
                elif event.key in (pygame.K_o,):
                    show_obstacles = not show_obstacles
                elif event.key in (pygame.K_r,):
                    if game_over:
                        # restart
                        snake = [(COLUMNS // 2, ROWS // 2), (COLUMNS // 2 - 1, ROWS // 2), (COLUMNS // 2 - 2, ROWS // 2)]
                        direction = RIGHT
                        pending_direction = RIGHT
                        food = random_position(set(snake))
                        obstacles = generate_obstacles(snake, food)
                        score = 0
                        paused = False
                        game_over = False

        if not paused and not game_over:
            # Avoid reversing direction directly
            if (pending_direction[0] * -1, pending_direction[1] * -1) != direction:
                direction = pending_direction

            head_x, head_y = snake[0]
            dx, dy = direction
            new_head = (head_x + dx, head_y + dy)

            # Wall wrapping behavior
            nx, ny = new_head
            # Wrap around screen edges
            nx = nx % COLUMNS
            ny = ny % ROWS
            new_head = (nx, ny)

            # Check collisions
            if new_head in snake:
                game_over = True
            elif show_obstacles and new_head in obstacles:
                game_over = True
            else:
                snake.insert(0, new_head)
                if new_head == food:
                    score += 1
                    food = random_position(set(snake) | obstacles)
                else:
                    snake.pop()

        # Draw
        screen.fill(BLACK)
        draw_grid(screen)

        # Food
        draw_cell(screen, food, RED)

        # Obstacles
        if show_obstacles:
            for obstacle in obstacles:
                draw_cell(screen, obstacle, PURPLE)

        # Snake
        for i, cell in enumerate(snake):
            color = DARK_GREEN if i == 0 else GREEN
            draw_cell(screen, cell, color)

        # HUD
        render_text(screen, f'Score: {score}', 24, YELLOW, (8, 8))
        render_text(screen, 'O: Toggle Obstacles', 20, WHITE, (8, 32))

        if paused:
            render_text(screen, 'PAUSED — press P to resume', 36, WHITE, (WINDOW_WIDTH // 2 - 200, WINDOW_HEIGHT // 2 - 18))
        if game_over:
            render_text(screen, 'GAME OVER', 64, RED, (WINDOW_WIDTH // 2 - 170, WINDOW_HEIGHT // 2 - 60))
            render_text(screen, 'Press R to restart or ESC to quit', 28, WHITE, (WINDOW_WIDTH // 2 - 200, WINDOW_HEIGHT // 2 + 16))

        pygame.display.flip()
        clock.tick(FPS)


if __name__ == '__main__':
    main()
