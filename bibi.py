from turtle import Turtle

class Ball:
    def __init__(self):
        super().__init__()
        self.ball=Turtle()

    def bolo(self):
        self.ball.fillcolor("white")
        self.ball.shape("circle")
        self.ball.penup()

    # def bolo_move(self):
    #     if self.ball.xcor() == 330 and self.ball.ycor() == 400 or -400:
    #         self.ball.forward(330)
    #         self.ball.left(120)
    #         self.ball.forward(400)
    #         self.ball.left(120)
    #         self.ball.forward(800)
    #         self.ball.right(120)
    #         self.ball.forward(330)










