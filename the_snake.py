"""
Imports for methods randomize_position() and reset().
Also variable for score of all time
"""
from random import choice, randint

import pygame as pg


def checking_apple_under_snake(method):
    """Checks for appearance of apple not under the snake and sets position."""
    def wrapper(self, snake=None):
        result = method(self)
        flag = True
        while flag:
            if snake is not None:
                if result not in snake:
                    self.position = result
                    flag = False
            else:
                self.position = result
                flag = False
            return
    return wrapper


# Константы для размеров поля и сетки:
SCREEN_WIDTH, SCREEN_HEIGHT = 640, 480
GRID_SIZE = 20
GRID_WIDTH = SCREEN_WIDTH // GRID_SIZE
GRID_HEIGHT = SCREEN_HEIGHT // GRID_SIZE
MIDDLE_OF_SCREEN = SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2

# Направления движения:
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)

# Цвет фона - черный:
BOARD_BACKGROUND_COLOR = (0, 0, 0)

# Цвет границы ячейки
BORDER_COLOR = (93, 216, 228)

# Цвет яблока
APPLE_COLOR = (0, 200, 0)

# Цвет змейки
SNAKE_COLOR = (255, 220, 255)

# Скорость движения змейки:
SPEED = 20

STARTING_SCORE = 0

# Настройка игрового окна:
screen = pg.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), 0, 32)

# Заголовок окна игрового поля:
pg.display.set_caption(f'Змейка. Лучший счет за сессию: {STARTING_SCORE}. '
                       f'Текущий счет: {STARTING_SCORE}.')
# Настройка времени:
clock = pg.time.Clock()


# Тут опишите все классы игры.
class GameObject():
    """Parent class for Apple and Snake classes."""

    def __init__(self, position=MIDDLE_OF_SCREEN, body_color=None):
        self.position = position
        self.body_color = body_color

    def draw(self):
        """Method-plug for children classes."""


class Apple(GameObject):
    """
    Class is responsible for drawing Apple and getting random position for it.
    Has two methods:
    randomize_position()
    draw()
    .
    """

    def __init__(self, position=MIDDLE_OF_SCREEN, body_color=APPLE_COLOR):
        super().__init__(position, body_color)
        self.body_color = APPLE_COLOR
        self.randomize_position()

    @checking_apple_under_snake
    def randomize_position(self):
        """
        Genereting random position for Apple and and sets
        the value of the attribute position with decorator if not under snake.
        """
        position_x = randint(0, SCREEN_WIDTH)
        position_y = randint(0, SCREEN_HEIGHT)
        position_x = position_x - (position_x % GRID_SIZE)
        position_y = position_y - (position_y % GRID_SIZE)
        return (position_x, position_y)

    def draw(self):
        """Drawing apple on screen."""
        rect = pg.Rect(self.position, (GRID_SIZE, GRID_SIZE))
        pg.draw.rect(screen, self.body_color, rect)
        pg.draw.rect(screen, BORDER_COLOR, rect, 1)


class Snake(GameObject):
    """
    Class is responsible for drawing, moving, updating direction and reseting
    Snake.
    Has five methods:
    get_head_position()
    move()
    update_direction()
    draw()
    reset()
    .
    """

    def __init__(self, position=MIDDLE_OF_SCREEN, body_color=SNAKE_COLOR):
        super().__init__(position, body_color)
        self.reset()
        self.direction = RIGHT
        self.body_color = SNAKE_COLOR
        self.last = None

    def get_head_position(self):
        """Returns head of Snake."""
        return self.positions[0]

    def move(self):
        """
        Is responsible for moving Snake in the screen with boundaries and
        going at another side of screen.
        """
        head_x, head_y = self.get_head_position()
        direction_x, direction_y = self.direction
        new_head_x = head_x + (direction_x * GRID_SIZE)
        new_head_y = head_y + (direction_y * GRID_SIZE)
        new_head = (new_head_x % SCREEN_WIDTH, new_head_y % SCREEN_HEIGHT)
        list.insert(self.positions, 0, new_head)
        self.last = self.positions[-1]
        if self.length < len(self.positions):
            list.pop(self.positions)

    def update_direction(self):
        """Updating direction if player set new direction."""
        if self.next_direction:
            self.direction = self.next_direction
            self.next_direction = None

    def draw(self):
        """Drawing Snake."""
        for position in self.positions[:-1]:
            rect = (pg.Rect(position, (GRID_SIZE, GRID_SIZE)))
            pg.draw.rect(screen, self.body_color, rect)
            pg.draw.rect(screen, BORDER_COLOR, rect, 1)
        head_rect = pg.Rect(self.get_head_position(), (GRID_SIZE, GRID_SIZE))
        pg.draw.rect(screen, self.body_color, head_rect)
        pg.draw.rect(screen, BORDER_COLOR, head_rect, 1)
        if self.last:
            last_rect = pg.Rect(self.last, (GRID_SIZE, GRID_SIZE))
            pg.draw.rect(screen, BOARD_BACKGROUND_COLOR, last_rect)

    def reset(self):
        """
        Is responsible for reset Snake to defualt if
        the head collides with the body of Snake and set random direction.
        """
        self.length = 1
        self.positions = [MIDDLE_OF_SCREEN]
        self.direction = choice((UP, DOWN, LEFT, RIGHT))
        self.next_direction = None


def quit_game():
    """Exiting game."""
    pg.quit()
    raise SystemExit


def handle_keys(game_object):
    """
    Tracs commands of player and changes direction depending on
    what key was pushed.
    """
    for event in pg.event.get():
        if event.type == pg.QUIT:
            quit_game()
        elif event.type == pg.KEYDOWN:
            if event.key == pg.K_UP and game_object.direction != DOWN:
                game_object.next_direction = UP
            elif event.key == pg.K_DOWN and game_object.direction != UP:
                game_object.next_direction = DOWN
            elif event.key == pg.K_LEFT and game_object.direction != RIGHT:
                game_object.next_direction = LEFT
            elif event.key == pg.K_RIGHT and game_object.direction != LEFT:
                game_object.next_direction = RIGHT
            elif event.key == pg.K_ESCAPE:
                quit_game()


def main():
    """
    Infinite cycle where the game going. Checks was eaten Apple or not;
    Did the snake encounter itself or not.
    Call for drawing and updating screen.
    """
    pg.init()
    apple = Apple()
    snake = Snake()
    score = STARTING_SCORE
    best_session_score = STARTING_SCORE
    while True:
        handle_keys(snake)
        snake.update_direction()
        snake.move()
        if snake.get_head_position() == apple.position:
            snake.length += 1
            apple.randomize_position(snake.positions)
            score += 1
            pg.display.set_caption(f'Змейка. Лучший счет за сессию: '
                                   f'{best_session_score}. '
                                   f'Текущий счет: {score}.')
        if snake.get_head_position() in snake.positions[4:]:
            snake.reset()
            screen.fill(BOARD_BACKGROUND_COLOR)
            best_session_score = max(best_session_score, score)
            score = STARTING_SCORE
            pg.display.set_caption(f'Змейка. Лучший счет за сессию: '
                                   f'{best_session_score}. '
                                   f'Текущий счет: {score}.')
        snake.draw()
        apple.draw()
        pg.display.update()
        clock.tick(SPEED)


if __name__ == '__main__':
    main()
