from turtle import Turtle,Screen
from screen import Score
from paddle import Paddle2
from bibi import Ball

turtle_p=Turtle()
turtle_s=Screen()
score=Score()
paddle=Paddle2()
ball=Ball()


score.colour()
score.paddle()
score.move_up()
score.move_down()

#####################################################
#Second paddle

paddle.paddle_1()
paddle.move_up()
paddle.move_down()

######################################################

ball.bolo()
#ball.bolo_move()
ball_x=2.5
ball_y=2.5

while True:
    turtle_s.update()
    ball.ball.setx(ball.ball.xcor() + ball_x)
    ball.ball.sety(ball.ball.ycor() + ball_y)

    if ball.ball.ycor() > 290:
        ball.ball.sety(290)
        ball_y *= -1

    if ball.ball.ycor() < -290:
        ball.ball.sety(-290)
        ball_y *= -1



    if 330< ball.ball.xcor()<360:
        if paddle.turt.ycor() - 50 < ball.ball.ycor() < paddle.turt.ycor() + 50:
            ball.ball.setx(330)
            ball_x *= -1

    if -360 < ball.ball.xcor() < -330:
        if score.turtle.ycor() - 50 < ball.ball.ycor() < score.turtle.ycor() + 50:
            ball.ball.setx(-330)
            ball_x *= -1

    if ball.ball.xcor() > 390:
        ball.ball.goto(0, 0)
        ball_x *= -1

    if ball.ball.xcor() < -390:
        ball.ball.goto(0, 0)
        ball_x *= -1








turtle_s.exitonclick()











