import random
import pygame
import sys

class SnakeGameLogic:
    def __init__(self, width, height, cell_size):
        self.width = width
        self.height = height
        self.cell_size = cell_size
        self.reset()

    def reset(self):
        self.snake = [(self.width // 2 // self.cell_size * self.cell_size,
                       self.height // 2 // self.cell_size * self.cell_size)]
        self.direction = (self.cell_size, 0)
        self.food = self._generate_food()
        self.score = 0
        self.game_over = False

    def _generate_food(self):
        while True:
            x = random.randrange(0, self.width, self.cell_size)
            y = random.randrange(0, self.height, self.cell_size)
            food = (x, y)
            if food not in self.snake:
                return food

    def change_direction(self, dx, dy):
        # Prevent reversing
        if (dx, dy) != (-self.direction[0], -self.direction[1]):
            self.direction = (dx, dy)

    def update(self):
        if self.game_over:
            return

        new_head = (self.snake[0][0] + self.direction[0],
                    self.snake[0][1] + self.direction[1])

        # Check wall collision
        if (new_head[0] < 0 or new_head[0] >= self.width or
            new_head[1] < 0 or new_head[1] >= self.height):
            self.game_over = True
            return

        # Check self collision
        if new_head in self.snake:
            self.game_over = True
            return

        self.snake.insert(0, new_head)

        # Check food collision
        if new_head == self.food:
            self.score += 1
            self.food = self._generate_food()
        else:
            self.snake.pop()

def main():
    pygame.init()

    # Constants
    WIDTH, HEIGHT = 600, 400
    CELL_SIZE = 20
    FPS = 10

    # Colors
    WHITE = (255, 255, 255)
    BLACK = (0, 0, 0)
    RED = (255, 0, 0)
    GREEN = (0, 255, 0)

    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Snake Game")
    clock = pygame.time.Clock()

    game = SnakeGameLogic(WIDTH, HEIGHT, CELL_SIZE)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    game.change_direction(0, -CELL_SIZE)
                elif event.key == pygame.K_DOWN:
                    game.change_direction(0, CELL_SIZE)
                elif event.key == pygame.K_LEFT:
                    game.change_direction(-CELL_SIZE, 0)
                elif event.key == pygame.K_RIGHT:
                    game.change_direction(CELL_SIZE, 0)
                elif event.key == pygame.K_r and game.game_over:
                    game.reset()

        game.update()

        screen.fill(BLACK)

        # Draw Snake
        for segment in game.snake:
            pygame.draw.rect(screen, GREEN, (*segment, CELL_SIZE, CELL_SIZE))

        # Draw Food
        pygame.draw.rect(screen, RED, (*game.food, CELL_SIZE, CELL_SIZE))

        # Draw Score
        font = pygame.font.SysFont(None, 35)
        score_text = font.render(f"Score: {game.score}", True, WHITE)
        screen.blit(score_text, (10, 10))

        if game.game_over:
            over_text = font.render("Game Over! Press R to Restart", True, WHITE)
            screen.blit(over_text, (WIDTH // 2 - 150, HEIGHT // 2))

        pygame.display.flip()
        clock.tick(FPS)

if __name__ == "__main__":
    main()
