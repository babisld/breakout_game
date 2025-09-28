from turtle import Turtle


class Paddle(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("square")
        self.color("white")
        self.shapesize(.2, 8, 2)
        self.penup()
        self.sety(-350)


class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("white")
        # self.shapesize(.2, 1, 2)
        self.penup()
        self.sety(-330)
class Brick(Turtle):
    def __init__(self, color, x, y):
        super().__init__()
        self.shape("square")
        self.color(color)
        self.shapesize(4, 7.5, 2)
        self.penup()
        self.sety(y)
        self.setx(x)

class Painter(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.penup()
        self.pencolor("white")
        self.line()
        self.scor = 0

        self.lives = 3
        self.refresh()

    def lose(self):
        self.pencolor("red")
        self.write("Game Over", align="center", font=("Arial", 26, "bold"))
    def line(self):
        self.goto(x=-490, y=375)

        self.pd()
        self.fd(1000)
        self.pu()
        self.goto(0, 0)
    def write_score(self):

        self.goto(y=380, x=360)
        self.write(f"Score: {self.scor}", font=("Arial", 13, "bold"))
    def write_lives(self):
        self.goto(y=380, x=-430)
        if self.lives == 1:

            self.pencolor("orange")
        self.write(f"Lives left: {self.lives}", font=("Arial", 13, "bold"))
        self.pencolor("white")
    def refresh(self):
        self.clear()
        self.write_score()
        self.write_lives()
        self.line()
    def win(self):
        self.pencolor("#0f0")
        self.write("You win!", align="center", font=("Arial", 26, "bold"))


