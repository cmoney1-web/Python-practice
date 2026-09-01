from turtle import Turtle

class otherpaddle(Turtle):
    
    def __init__(self):
        super().__init__()
        self.goto(-350,0)
        self.shape("square")
        self.color("white")
        self.shapesize(stretch_wid=5, stretch_len=1)#by default the turtle size is 20X20
        
    def up(self):
        self.penup()
        self.sety(self.ycor()+20)
        
    def down(self):
        self.penup()
        self.sety(self.ycor()-20)#sety means go to positon 20 and ycor menas move up by 20
    