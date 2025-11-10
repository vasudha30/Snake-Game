# Snake Exercises & Challenges

1. **Understand `logic.py`**
   - Read `next_head`, `place_food`, and `Snake.step`.
   - Walk through an example: starting at (5,5) moving RIGHT, what is the head after two steps?

2. **Add levels**
   - Make the game speed increase every 5 points.
   - Add walls that appear after level 3.

3. **Score persistence**
   - Save the high score to disk in a `.txt` file and display it on screen.

4. **AI mode**
   - Write a simple algorithm to move the snake toward the food without crashing (greedy).

5. **Unit tests**
   - Add tests that confirm `place_food` never places food inside the snake, and `next_head` returns correct coordinates.

6. **Optional: graphics**
   - Replace square blocks with sprites; add an eat sound using `pygame.mixer`.
