from turtle import Screen
from player import Turtle, Ball, Blocks
from player import Scoreboard
import time

screen = Screen()
screen.bgcolor("black")
screen.setup(width=800, height=600)
screen.title("Breakout Game")

ball = Ball()
scoreboard = Scoreboard()

player = Turtle()
player.teleport(0,-260)
player.color("white")
player.shape("square")
player.penup()
player.shapesize(1,5)

blocks = []

def block_layer(y):
    start_x = -320
    for n in range(8):
        block = Blocks()
        block.teleport(start_x + n * 90, y)  # 80 is block spacing, adjust as needed
        blocks.append(block)

block_layer(y=180)
block_layer(y=130)

def go_right():
    x = player.xcor() + 20
    player.goto(x,player.ycor())

def go_left():
    x = player.xcor() - 20
    player.goto(x,player.ycor())

gameon = True
while gameon:
    time.sleep(0.1)
    screen.update()
    if scoreboard.lives == 0:
        scoreboard.end()
        gameon = False
    else:
        ball.move()

    if ball.xcor() > 380 or ball.xcor() < -380:
        ball.bounce2()

    if ball.ycor()>280:
        ball.bounce()

    if ball.distance(player) < 30 and ball.ycor() > -280 and ball.y_move < 0:
        ball.bounce()

    elif ball.ycor()< -300:
        ball.teleport(0,0)
        scoreboard.live_score()

    for block in blocks[:]:  # Use a slice to safely modify the list while iterating
        if ball.distance(block) < 30:
            block.hideturtle()   # Make the block disappear
            blocks.remove(block) # Remove from list
            ball.bounce()        # Make ball bounce back
            scoreboard.l_point()
            break  # Prevent multiple bounces in one frame
    
    if blocks == "":
        block_layer(y=180)
        block_layer(y=130)

    screen.listen()
    screen.onkey(go_right, "Right")
    screen.onkey(go_left, "Left")

screen.exitonclick()
