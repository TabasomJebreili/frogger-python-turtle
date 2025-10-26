import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)
screen.listen()
turtle = Player()
score = Scoreboard()
screen.onkey(turtle.move, "Up")
all_cars = CarManager()

game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()

    all_cars.create_car()
    all_cars.move_car()

    for vehicles in all_cars.cars:
        if turtle.distance(vehicles) < 28:
            game_is_on = False
            score.game_over()

    if turtle.ycor() > 280:
        turtle.new()
        score.level_up()
        all_cars.level_car_up()


screen.exitonclick()