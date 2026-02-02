import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("white")
screen.tracer(0)

player = Player()
scoreboard = Scoreboard()


car_manager = CarManager()
car_manager.fun_cars()


screen.listen()
screen.onkey(player.move, "Up")

speed = 0.1
game_is_on = True
while game_is_on:
    time.sleep(speed)
    screen.update()



    for i in car_manager.LIST_INI:
        i.move_play()
        if player.distance(i) < 20:
            game_is_on = False
            scoreboard.finale()



    if player.ycor() > 290:
        screen.clearscreen()
        screen.tracer(0)
        player = Player()
        speed -= 0.01

        car_manager = CarManager()
        car_manager.fun_cars()
        scoreboard.plus_score()
        screen.listen()
        screen.onkey(player.move, "Up")
        screen.update()



screen.exitonclick()