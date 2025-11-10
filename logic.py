# logic.py - pure-python snake logic used by tests and the game loop
from collections import deque
import random

UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)

def next_head(head, direction):
    """Return the next head coordinate given direction."""
    return (head[0] + direction[0], head[1] + direction[1])

def place_food(width, height, snake_cells):
    """Place food in a random empty cell."""
    empty = [(x, y) for x in range(width) for y in range(height) if (x,y) not in snake_cells]
    return random.choice(empty) if empty else None

class Snake:
    def __init__(self, init_pos):
        self.body = deque([init_pos])  # head at left
        self.dir = RIGHT

    def step(self, grow=False):
        head = self.body[0]
        new_head = next_head(head, self.dir)
        self.body.appendleft(new_head)
        if not grow:
            self.body.pop()
        return new_head

    def set_direction(self, direction):
        # prevent reversing
        opposite = (-self.dir[0], -self.dir[1])
        if direction != opposite:
            self.dir = direction
