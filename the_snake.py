"""
Imports for methods randomize_position() and reset().
Also variable for score of all time
"""
from random import choice, randint

import pygame as pg

from score import the_best_score_of_all_time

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

best_score_game = the_best_score_of_all_time

# Настройка игрового окна:
screen = pg.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), 0, 32)

# Заголовок окна игрового поля:
pg.display.set_caption(f'Змейка. '
                       f'Лучший счет за все игры: '
                       f'{best_score_game}. '
                       f'Лучший счет за сессию: {STARTING_SCORE}. '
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

    def randomize_position(self):
        """
        Genereting random position for Apple and and sets
        the value of the attribute position.
        """
        position_x = randint(0, SCREEN_WIDTH)
        position_y = randint(0, SCREEN_HEIGHT)
        position_x = position_x - (position_x % GRID_SIZE)
        position_y = position_y - (position_y % GRID_SIZE)
        self.position = (position_x, position_y)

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
        self.lenght = 1
        self.positions = [MIDDLE_OF_SCREEN]
        self.direction = RIGHT
        self.next_direction = None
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
        head = self.get_head_position()
        new_head = (head[0] + (self.direction[0] * GRID_SIZE),
                    head[1] + (self.direction[1] * GRID_SIZE))
        if new_head[0] >= SCREEN_WIDTH:
            new_head = (0, new_head[1])
        elif new_head[0] <= -1:
            new_head = (SCREEN_WIDTH, new_head[1])
        elif new_head[1] >= SCREEN_HEIGHT:
            new_head = (new_head[0], 0)
        elif new_head[1] <= -1:
            new_head = (new_head[0], SCREEN_HEIGHT)
        list.insert(self.positions, 0, new_head)
        self.last = self.positions[-1]
        if self.lenght < len(self.positions):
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
        head_rect = pg.Rect(self.positions[0], (GRID_SIZE, GRID_SIZE))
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
        self.lenght = 1
        self.positions = [MIDDLE_OF_SCREEN]
        self.direction = choice((UP, DOWN, LEFT, RIGHT))


def handle_keys(game_object):
    """
    Tracs commands of player and changes direction depending on
    what key was pushed.
    """
    for event in pg.event.get():
        if event.type == pg.QUIT:
            pg.quit()
            raise SystemExit
        elif event.type == pg.KEYDOWN:
            if event.key == pg.K_UP and game_object.direction != DOWN:
                game_object.next_direction = UP
            elif event.key == pg.K_DOWN and game_object.direction != UP:
                game_object.next_direction = DOWN
            elif event.key == pg.K_LEFT and game_object.direction != RIGHT:
                game_object.next_direction = LEFT
            elif event.key == pg.K_RIGHT and game_object.direction != LEFT:
                game_object.next_direction = RIGHT


def best_score_of_time(score, best_session_score, the_best_score):
    """Function updating best score of all time and saves it in score.py."""
    if the_best_score < score:
        the_best_score = score
    elif the_best_score < best_session_score:
        the_best_score = best_session_score
    with open('score.py', 'w', encoding='utf-8') as op:
        op.write(f'"""Stores best score of all time plaing the snake."""\n'
                 f'the_best_score_of_all_time = {best_score_game}')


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
            snake.lenght += 1
            apple.randomize_position()
            score += 1
            best_score_of_time(score, best_session_score,
                               best_score_game)
            pg.display.set_caption(f'Змейка. '
                                   f'Лучший счет за все игры: '
                                   f'{best_score_game}. '
                                   f'Лучший счет за сессию: '
                                   f'{best_session_score}. '
                                   f'Текущий счет: {score}.')
        try:
            list.index(snake.positions, snake.get_head_position(), 1)
            result = True
        except ValueError:
            result = False
        else:
            if result:
                snake.reset()
                screen.fill(BOARD_BACKGROUND_COLOR)
                best_session_score = max(best_session_score, score)
                best_score_of_time(score, best_session_score,
                                   best_score_game)
                score = STARTING_SCORE
                pg.display.set_caption(f'Змейка. '
                                       f'Лучший счет за все игры: '
                                       f'{best_score_game}. '
                                       f'Лучший счет за сессию: '
                                       f'{best_session_score}. '
                                       f'Текущий счет: {score}.')
        snake.draw()
        apple.draw()
        pg.display.update()
        clock.tick(SPEED)


if __name__ == '__main__':
    main()
