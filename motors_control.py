"""Модель двух двигателей робота без подключения к электронике."""

import time

STEP = 10
DELAY = 0.2


def next_speed(current, target):
    """За один шаг меняем скорость максимум на 10 процентных пунктов."""
    if current < target:
        return min(current + STEP, target)
    return max(current - STEP, target)


def parse_speeds(text):
    parts = text.split()
    if len(parts) != 2:
        raise ValueError("Нужно два числа, например 35 -20.")
    try:
        left, right = map(int, parts)
    except ValueError:
        raise ValueError("Скорости должны быть целыми числами.") from None
    if not (-100 <= left <= 100 and -100 <= right <= 100):
        raise ValueError("Допустимы значения от -100 до 100.")
    return left, right


class Robot:
    def __init__(self):
        self.left = 0
        self.right = 0

    def set_speed(self, left, right):
        self.left = left
        self.right = right
        print(f"Левый {self.left:+4d}%    Правый {self.right:+4d}%")

    def move_to(self, left, right):
        while (self.left, self.right) != (left, right):
            self.set_speed(next_speed(self.left, left),
                           next_speed(self.right, right))
            time.sleep(DELAY)

    def stop(self):
        self.set_speed(0, 0)


def main():
    robot = Robot()
    print("Введи две скорости от -100 до 100, stop для остановки или q для выхода.")
    try:
        while True:
            command = input("Команда > ").strip().lower()
            if command == "q":
                break
            if command == "stop":
                robot.stop()
                continue
            try:
                left, right = parse_speeds(command)
            except ValueError as error:
                print(error)
                continue
            robot.move_to(left, right)
    except (EOFError, KeyboardInterrupt):
        print()
    finally:
        robot.stop()


if __name__ == "__main__":
    main()
