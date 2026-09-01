from turtle import Turtle




class Ball(Turtle):
    
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.penup()
        self.color("white")
        self.shapesize(stretch_len=1, stretch_wid=1)
        self.speed("fastest")
        self.goto(0,0)
        self.x_move=10
        self.y_move=10
        self.move_speed=0.1
        
        
    def move(self):#actually move the ball
        #the code below is the easiest way to do it
        # self.sety(self.ycor()+self.x_move)#sety means got to y and selfycor means move up by 20 pixels
        # self.setx(self.xcor()+self.y_move)
        new_x=self.xcor()+self.x_move
        new_y=self.ycor()+self.y_move
        self.goto(new_x,new_y)
        
        
    def bounce_y(self):#changes which direction to move
          self.y_move*=-1  #if it used to be minius then we need to it be + 10 reverses the direction 
    def bounce_x(self): #bounces in the x direction
            self.x_move*=-1
            self.move_speed*=0.7 #increase in speed by reducing the reducing the number
            
    def reset_position(self):
        self.goto(0,0)
        self.bounce_x()#reverse it x_axis
        self.move_speed=0.1