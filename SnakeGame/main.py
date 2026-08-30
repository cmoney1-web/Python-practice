from turtle import Screen
import time
from Snake import Snake
from food import Food
from Score import Score

screen=Screen()
screen.setup(width=600,height=600)
screen.bgcolor("green")
screen.title("My snake Game")
screen.tracer(0)#controls how the turtle draws/ refreshes animation on the screen

snake=Snake()
food=Food()
scoreboard=Score()


screen.listen()
#keyboard controls
screen.onkey(snake.up, "Up")
screen.onkey(snake.down, "Down")
screen.onkey(snake.left, "Left")
screen.onkey(snake.right, "Right")
game_is_on=True

game_is_on = True

while game_is_on:
    screen.update()
    time.sleep(0.1)
    snake.move()

    # Detect collision with food
    if snake.head.distance(food) < 15:
        food.refresh()
        scoreboard.increasesocre()
        snake.extend()

    # Detect collision with wall

    if snake.head.xcor() > 280 or snake.head.xcor()<-290 or snake.head.ycor() > 280 or snake.head.ycor()< -280:
        game_is_on = False
        scoreboard.game_over()
        
    #detect collsion with the wall
    for segment in snake.segment:#loop thru the segemnts in the object
        if segment==snake.head:
            pass
        elif snake.head.distance(segment)<10:
            game_is_on=False
            scoreboard.game_over()
            

screen.exitonclick()