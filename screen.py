
from turtle import Turtle,Screen
from random import Random
from bibi import Ball


class Score:
    def __init__(self):
        super().__init__()
        self.turtle=Turtle()
        self.screen=Screen()
        self.rand=Random()
        self.screen.listen()
        self.bb=Ball()
        self.screen.onkeyrelease(self.move_up,"q")
        self.screen.onkeyrelease(self.move_down,"a")


    def colour(self):
        self.screen.screensize(200, 600)
        self.screen.colormode(255)
        self.screen.bgcolor(0,0,0)
        self.turtle.color(255,255,255)




    def paddle(self):
        self.turtle.shape("square")
        self.turtle.shapesize(5, 1, 1)
        self.turtle.penup()
        self.turtle.setpos (-350, 0)

    def move_up(self):
        self.turtle.sety(self.turtle.ycor() + 30)

    def move_down(self):
        self.turtle.sety(self.turtle.ycor() + -30)


























