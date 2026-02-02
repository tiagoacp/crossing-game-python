from turtle import Turtle
import random




COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]

STARTING_MOVE_DISTANCE = 10


class CarManager(Turtle):

    def __init__(self):
        super().__init__()
        self.LIST_INI = []
        self.shape("square")
        self.color(random.choice(COLORS))
        self.penup()
        self.resizemode("user")
        self.shapesize(1, 2)
        self.setheading(180)
        self.start_move()
        self.move_play()

    def fun_cars(self):
        for i in range(100):
            car_manager = CarManager()
            self.LIST_INI.append(car_manager)

    def start_move(self):
        new_x = random.randint(250, 5000)
        new_y = random.randint(-250, 250)
        self.goto(new_x, new_y)

    def move_play(self):
        self.forward(STARTING_MOVE_DISTANCE)








