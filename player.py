from turtle import Turtle
import random

turtle = Turtle()

class Player:
    def __init__(self):
        turtle.color("white")
        turtle.shape("square")
        turtle.shapesize(1,5)

class Blocks(Turtle):
    def __init__(self):
        super().__init__()
        self.color("green")
        self.shape("square")
        self.shapesize(2, 4)
        self.penup()

class Ball(Turtle):
    def __init__(self):
        super().__init__()
        y = random.randint(-280,280)
        self.shape("circle")
        self.color("white")
        self.penup()
        self.speed(1)
        self.teleport(0,-220)
        self.x_move = 10
        self.y_move = 10

    def move(self):
        new_x = self.xcor() +self.x_move
        new_y = self.ycor() +self.y_move
        self.goto(new_x,new_y)

    def bounce(self):
        self.y_move*= -1

    def bounce2(self):
        self.x_move*= -1

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.penup()
        self.hideturtle()
        self.l_score = 0
        self.lives = 1
        self.update()

    def update(self):
        self.clear()
        self.goto(-300, 230)
        self.write(self.l_score, align="center", font=("Courier", 50, "normal"))
        self.goto(300, 230)
        self.write(self.lives, align="center", font=("Courier", 50, "normal"))

    def end(self):
        self.clear()
        self.goto(0, 0)
        self.write("GAME IS OVER", align="center", font=("Courier", 50, "normal"))
        self.goto(0, -150)
        self.write(f"Score: {self.l_score}", align="center", font=("Courier", 50, "normal"))

    def l_point(self):
        self.l_score += 50
        self.update()

    def live_score(self):
        self.lives -= 1
        self.update()