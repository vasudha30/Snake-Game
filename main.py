# Simple Snake game using Pygame. This file handles drawing and game loop.
import pygame, sys, random
from .logic import Snake, next_head, place_food, UP, DOWN, LEFT, RIGHT

CELL = 20
GRID_W, GRID_H = 30, 20  # results in 600x400 window
WIDTH, HEIGHT = GRID_W * CELL, GRID_H * CELL

def draw_grid(screen):
    for x in range(0, WIDTH, CELL):
        pygame.draw.line(screen, (40,40,40), (x,0), (x,HEIGHT))
    for y in range(0, HEIGHT, CELL):
        pygame.draw.line(screen, (40,40,40), (0,y), (WIDTH,y))

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption('Snake - modular')
    clock = pygame.time.Clock()
    snake = Snake((GRID_W//2, GRID_H//2))
    food = place_food(GRID_W, GRID_H, snake.body)
    font = pygame.font.SysFont('Arial', 20)
    score = 0

    running = True
    while running:
        clock.tick(10)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    snake.set_direction(UP)
                elif event.key == pygame.K_DOWN:
                    snake.set_direction(DOWN)
                elif event.key == pygame.K_LEFT:
                    snake.set_direction(LEFT)
                elif event.key == pygame.K_RIGHT:
                    snake.set_direction(RIGHT)

        new_head = snake.step(grow=False)
        # check collisions
        hx, hy = new_head
        if not (0 <= hx < GRID_W and 0 <= hy < GRID_H) or new_head in list(snake.body)[1:]:
            # game over: reset
            snake = Snake((GRID_W//2, GRID_H//2))
            food = place_food(GRID_W, GRID_H, snake.body)
            score = 0
            continue

        if new_head == food:
            snake.step(grow=True)  # grow once more
            score += 1
            food = place_food(GRID_W, GRID_H, snake.body)

        screen.fill((0,0,0))
        draw_grid(screen)
        # draw food
        if food:
            fx, fy = food
            pygame.draw.rect(screen, (200,50,50), (fx*CELL, fy*CELL, CELL, CELL))
        # draw snake
        for i, (x,y) in enumerate(snake.body):
            rect = (x*CELL, y*CELL, CELL, CELL)
            color = (100,200,100) if i==0 else (50,150,50)
            pygame.draw.rect(screen, color, rect)
        score_surf = font.render(f'Score: {score}', True, (255,255,255))
        screen.blit(score_surf, (5,5))
        pygame.display.flip()

    pygame.quit()
    sys.exit()

if __name__ == '__main__':
    main()
