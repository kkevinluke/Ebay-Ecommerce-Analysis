import unittest
from snake import SnakeGameLogic

class TestSnakeGameLogic(unittest.TestCase):
    def setUp(self):
        self.width = 600
        self.height = 400
        self.cell_size = 20
        self.game = SnakeGameLogic(self.width, self.height, self.cell_size)

    def test_initial_state(self):
        self.assertEqual(len(self.game.snake), 1)
        self.assertEqual(self.game.score, 0)
        self.assertFalse(self.game.game_over)

    def test_movement(self):
        initial_head = self.game.snake[0]
        self.game.update()
        new_head = self.game.snake[0]
        self.assertEqual(new_head, (initial_head[0] + self.cell_size, initial_head[1]))

    def test_change_direction(self):
        self.game.change_direction(0, self.cell_size) # Down
        self.game.update()
        self.assertEqual(self.game.snake[0][1], self.height // 2 // self.cell_size * self.cell_size + self.cell_size)

    def test_prevent_reverse(self):
        initial_direction = self.game.direction
        self.game.change_direction(-self.cell_size, 0) # Attempt to reverse
        self.assertEqual(self.game.direction, initial_direction)

    def test_eat_food(self):
        # Place food right in front of the snake
        self.game.food = (self.game.snake[0][0] + self.cell_size, self.game.snake[0][1])
        self.game.update()
        self.assertEqual(len(self.game.snake), 2)
        self.assertEqual(self.game.score, 1)

    def test_wall_collision(self):
        # Move snake to the right wall
        while not self.game.game_over:
            self.game.update()
        self.assertTrue(self.game.game_over)

    def test_self_collision(self):
        # Manually set snake segments to a state that will collide on the next move
        self.game.snake = [
            (100, 100),
            (120, 100),
            (120, 120),
            (100, 120)
        ]
        self.game.direction = (0, 20) # Down
        # Current head (100, 100) + (0, 20) = (100, 120) which is in the snake
        self.game.update()
        self.assertTrue(self.game.game_over)

if __name__ == '__main__':
    unittest.main()
