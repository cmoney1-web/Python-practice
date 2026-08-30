from turtle import Turtle
X_AXIS=0
Y_AXCIS=250
class Score(Turtle):
    
        def __init__(self):
            super().__init__()
            self.score=0
            self.color("white")
            self.penup()
            self.goto(X_AXIS,Y_AXCIS)
            self.write(f"Score: {self.score}", align="center", font=("Arial",24,"normal"))
            self.hideturtle()
            
            
        def update_scoreboard(self):
            self.write(f"Score: {self.score}", align="center", font=("Arial",24,"normal"))
            
        def increasesocre(self):
            self.score+=1
            self.clear()#clears the previous text that was written
            self.update_scoreboard()
            
        def game_over(self):
            self.clear()
            self.goto(0,0)
            self.write(f"Game over nigga", align="center", font=("Arial",24,"normal"))
            
        def win(self):
            self.clear()
            self.goto(0,0)
            self.write(f"you win", align="center", font=("Arial",24,"normal"))