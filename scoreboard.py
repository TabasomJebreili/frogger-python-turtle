from turtle import Turtle

FONT = ("Courier", 20, "normal")


class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.penup()
        self.goto(0, 260)
        self.num = 0
        self.write_score()

    def write_score(self):
        self.clear()
        self.write(f"Level: {self.num}", align="center", font=FONT)

    def level_up(self):
        self.num += 1
        self.write_score()

    def game_over(self):
        self.goto(0, 0)
        self.write("Game Over!", align="center", font=FONT)