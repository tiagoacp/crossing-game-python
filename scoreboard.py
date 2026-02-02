from turtle import Turtle
FONT = ("Courier", 24, "normal")


class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()
        self.score = 1
        self.penup()
        self.color("black")
        self.hideturtle()
        self.goto(-200, 230)
        self.write(f"level : {self.score}", False,"center" , FONT)

    def plus_score(self):
        self.clear()
        self.score += 1
        self.write(f"level : {self.score}", False, "center", FONT)

    def finale(self):
        self.goto(0, 0)
        self.write("Game Over", False, "center", FONT)