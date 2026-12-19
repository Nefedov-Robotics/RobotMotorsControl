
"""Модель двух двигателей робота без подключения к электронике."""





class Robot:

    def __init__(self):

        self.left = 0

        self.right = 0



    def set_speed(self, left, right):

        self.left = left

        self.right = right

        print(f"Левый {self.left:+4d}%    Правый {self.right:+4d}%")



    def stop(self):

        self.set_speed(0, 0)





if __name__ == "__main__":

    robot = Robot()

    robot.set_speed(40, 40)

    robot.set_speed(20, 40)

    robot.stop()

