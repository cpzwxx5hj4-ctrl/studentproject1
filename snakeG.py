import random
from typing import List, Tuple


class SnakeGame:
    def __init__(self):
        self.size = None
        self.snake = []
        self.food = None
        self.direction = None

    # Метод инициализации нового уровня игры
    def new_level(self, size):
        if size not in [10, 15, 20]:
            raise ValueError("Invalid field size")

        self.size = size
        start_pos = (size // 2, size // 2)
        self.snake = [start_pos]
        self.spawn_food()
        self.direction = {'w': (-1, 0), 's': (1, 0), 'a': (0, -1), 'd': (0, 1)}

    # Генерация новой позиции пищи
    def spawn_food(self):
        while True:
            x = random.randint(0, self.size - 1)
            y = random.randint(0, self.size - 1)
            pos = (x, y)

            if pos not in self.snake:
                self.food = pos
                break

    # Проверяем столкновение головы змеи с телом или границами
    def is_collision(self):
        head_x, head_y = self.snake[-1]
        return (
                head_x < 0 or head_x >= self.size or
                head_y < 0 or head_y >= self.size or
                len(set(self.snake)) != len(self.snake)
        )

    # Обработка движения змеи
    def move_snake(self, direction_key):
        dx, dy = self.direction.get(direction_key, (0, 0))
        head_x, head_y = self.snake[-1]
        next_head = (head_x + dx, head_y + dy)

        if next_head == self.food:
            self.snake.append(next_head)
            self.spawn_food()
        else:
            tail = self.snake.pop(0)
            self.snake.append(next_head)

    # Отображаем игровое поле
    def draw_field(self):
        for i in range(self.size):
            row = ''
            for j in range(self.size):
                cell = '.'

                if (i, j) == self.food:
                    cell = '*'
                elif (i, j) in self.snake:
                    cell = '@'

                row += f'{cell} '
            print(row)
        print(f'Snake length: {len(self.snake)}')


# Основная логика игры
def main():
    game = SnakeGame()
    valid_sizes = ['10', '15', '20']

    # Выбор размера поля
    while True:
        user_input = input('Choose field size (10, 15, 20): ')
        if user_input in valid_sizes:
            game.new_level(int(user_input))
            break
        else:
            print('Invalid choice.')

    # Игра продолжается пока игрок не проиграет
    while True:
        game.draw_field()  # рисуем поле

        if game.is_collision():  # проверка столкновения
            print('Game Over!')
            break

        # получение команды игрока
        command = input('Enter w/a/s/d to move snake: ').strip().lower()
        if command not in ('w', 'a', 's', 'd'):
            continue

        try:
            game.move_snake(command)
        except KeyError:
            pass


if __name__ == "__main__":
    main()