from turtle import Turtle,Screen
from bibi import Ball

class Paddle2:
    def __init__(self):
        super().__init__()
        self.turt=Turtle()
        self.scree=Screen()
        self.scree.listen()
        self.b=Ball()
        self.scree.onkeyrelease(self.move_up, "p")
        self.scree.onkeyrelease(self.move_down, "l")

    def paddle_1(self):
        self.turt.fillcolor("white")
        self.turt.shape("square")
        self.turt.shapesize(5, 1, 1)
        self.turt.penup()
        self.turt.setpos(350, 0)

    def move_up(self):
        self.turt.sety(self.turt.ycor() + 30)

    def move_down(self):
        self.turt.sety(self.turt.ycor() + -30)


