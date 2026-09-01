from turtle import Turtle, Screen
from userpaddle import Userpaddle
from otherpaddle import otherpaddle
from ball import Ball
from score import score
import time
screen=Screen()
screen.setup(width=800, height=600)
screen.title("my paddle game")
screen.bgcolor("black")

line = Turtle()
line.color("white")
line.penup()
line.goto(0, 300)
line.setheading(270)  

for _ in range(30):
    line.pendown()
    line.forward(10)
    line.penup()
    line.forward(10)

line.hideturtle()


right_p=Userpaddle()
lelft_p=otherpaddle()
ball=Ball()
score1=score()

screen.listen()
screen.onkey(right_p.up,"Up")
screen.onkey(right_p.down,"Down")
screen.onkey(lelft_p.up,"w")
screen.onkey(lelft_p.down,"s")

    




game_on=True
while game_on:
    screen.update()
    time.sleep(ball.move_speed)
    ball.move()
    if ball.ycor()<-270 or ball.ycor()>270:
        ball.bounce_y()
    #collison with right paddle
    if (ball.distance(right_p) < 60 and ball.xcor() > 320) or \
       (ball.distance(lelft_p) < 60 and ball.xcor() < -320):
        ball.bounce_x()
        
    #detect right paddle misses
    if ball.xcor()>380:
        ball.reset_position()
        score1.increasescore_left()
        
        #detect left paddle misses
    if ball.xcor()<-380:
        ball.reset_position()
        score1.increasescore_right()


screen.exitonclick()