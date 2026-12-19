import unittest
from unittest.mock import patch

from motors_control import Robot, next_speed, parse_speeds


class MotorTests(unittest.TestCase):
    def test_limits(self):
        self.assertEqual(parse_speeds("  -100   100 "), (-100, 100))

    def test_bad_input(self):
        for text in ("", "10", "0 0 0", "abc 1", "1.5 0", "101 0", "0 -101"):
            with self.subTest(text=text), self.assertRaises(ValueError):
                parse_speeds(text)

    def test_last_step(self):
        self.assertEqual(next_speed(30, 35), 35)
        self.assertEqual(next_speed(-10, -13), -13)
        self.assertEqual(next_speed(20, 20), 20)

    def test_change_direction(self):
        self.assertEqual(next_speed(20, -40), 10)
        self.assertEqual(next_speed(-10, 30), 0)

    @patch("motors_control.time.sleep")
    @patch("builtins.print")
    def test_two_motors_and_stop(self, output, sleep):
        robot = Robot()
        robot.move_to(35, -20)
        self.assertEqual((robot.left, robot.right), (35, -20))
        self.assertEqual(sleep.call_count, 4)
        robot.stop()
        self.assertEqual((robot.left, robot.right), (0, 0))


if __name__ == "__main__":
    unittest.main()
