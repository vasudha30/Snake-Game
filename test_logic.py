from snake_game.logic import next_head, place_food, Snake, RIGHT

def test_next_head():
    assert next_head((5,5), RIGHT) == (6,5)

def test_place_food_not_in_snake():
    snake = Snake((0,0))
    snake.body.append((1,0))
    food = place_food(4,4, snake.body)
    assert food not in snake.body
