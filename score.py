from turtle import Turtle

class score(Turtle):



    def __init__(self):
        super().__init__()
        self.score=0
        self.color("white")
        self.penup()
        self.goto(-100,200)
        self.l_score=0
        self.r_score=0
        self.goto(-100,200)
        self.write(self.l_score, align="center", font=("Courier",70,"normal"))
        self.hideturtle()
        self.goto(100,200)
        self.write(self.r_score, align="center", font=("Courier",70,"normal"))
        self.hideturtle()
        
    def update_score(self):
        self.clear()

    # Left score
        self.goto(-100, 200)
        self.write(self.l_score, align="center", font=("Courier", 70, "normal"))

    # Right score
        self.goto(100, 200)
        self.write(self.r_score, align="center", font=("Courier", 70, "normal"))
        
    def increasescore_right(self):
        self.r_score += 1
        self.update_score()

    def increasescore_left(self):
        self.l_score += 1
        self.update_score()

        
        
                      
    def game_over(self):
        self.clear()
        self.goto(0,0)
        self.write(f"Game over nigga", align="center", font=("Arial",24,"normal"))
                    
    def win(self):
        self.clear()
        self.goto(0,0)
        self.write(f"you win", align="center", font=("Arial",24,"normal"))