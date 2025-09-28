import time
from turtle import tracer, Screen, speed, listen, update
speeds = {"BALL_SPEED": 1, "X_DIR": 1, "Y_DIR": 1}

from misc import Paddle, Ball, Brick, Painter


tracer(n=0)
painter = Painter()
# painter.line()
window = Screen()
speed(10000)
window.bgcolor("black")
paddle = Paddle()

listen()
window.onkeypress(fun=lambda: paddle.fd(10) if paddle.xcor() < 395 else None, key="Right")
window.onkeypress(fun=lambda: paddle.fd(10) if paddle.xcor() < 395 else None, key="d")
window.onkeypress(fun=lambda: paddle.fd(-10) if paddle.xcor() > -395 else None, key="Left")
window.onkeypress(fun=lambda: paddle.fd(-10) if paddle.xcor() > -395 else None, key="a")

ball = Ball()


bricks = []
def set_bricks():
    for i in range(330, 44, -95):
        for _ in range(-405, 410, 160):
            bricks.append(Brick({330: "red", 235: "orange", 140: "yellow", 45: "green"}[i], _, i))


set_bricks()
update()
def difference(x, y):
    if x - y >= 0:
        return x - y
    return y - x

game_speed = 0.001
def start_game():
    BALL_SPEED = 1
    score = 0
    x_dir = 1
    y_dir = 1
    def do_nothing():
        pass
    window.onkeypress(fun=do_nothing, key="Up")
    game = True
    while game:
        ball.setx(ball.xcor()+BALL_SPEED*x_dir)
        ball.sety(ball.ycor() + BALL_SPEED*y_dir)
        # Check contact

        for brick in bricks:
            # vert contact with bricks

            if difference(ball.ycor(), brick.ycor()) <= 51:
                if difference(ball.xcor(), brick.xcor()) < 80:
                    brick.hideturtle()
                    bricks.remove(brick)
                    y_dir *= -1
                    painter.scor += 100
                    painter.refresh()

            # Horizontal contact with bricks
            if difference(ball.xcor(), brick.xcor()) <= 81:
                if difference(ball.ycor(), brick.ycor()) < 50:
                    brick.hideturtle()

                    bricks.remove(brick)
                    x_dir *= -1
                    painter.scor += 100
                    painter.refresh()
        if len(bricks) == 0:

            game = False
            painter.win()
        if ball.ycor() == 370:
            y_dir *= -1
            # contact with edges
        if ball.xcor() in [465, -465]:
            x_dir *= -1

        # contact with paddle
        if ball.ycor() == -337:
            if difference(paddle.xcor(), ball.xcor()) < 90:
                y_dir *= -1

        # fall down
        if ball.ycor() < -360:
            painter.lives -= 1


            if painter.lives == 0:
                for brick in bricks:
                    # bricks.remove(brick)
                    brick.hideturtle()
                game = False
                painter.lose()
            else:
                painter.refresh()
                ball.hideturtle()
                update()
                time.sleep(1)
                ball.goto(paddle.xcor(), -330)

                # x_dir = 1
                y_dir = 1
                ball.showturtle()
                for _ in range(3):
                    ball.hideturtle()
                    update()
                    time.sleep(.5)
                    ball.showturtle()
                    update()
                    time.sleep(.5)









        update()

        time.sleep(game_speed)

window.onkeypress(fun=start_game, key="Up")

window.mainloop()
