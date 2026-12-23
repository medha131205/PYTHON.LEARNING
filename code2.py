
import turtle
import math

screen = turtle.Screen()
screen.setup(800, 800)
screen.bgcolor("black")

pen = turtle.Turtle()
pen.hideturtle()
pen.color("lightpink")
pen.speed(0)
pen.pensize(2)

for scale in range(10, 16):
    pen.penup()
    t = 0
    x = 15 * math.sin(t) ** 3
    y = (12 * math.cos(t) - 4 * math.cos(2*t)
         - 2 * math.cos(3*t) - math.cos(4*t))

    pen.goto(x * scale, y * scale)
    pen.pendown()

    for i in range(116):
        t = i * math.tau / 115
        x = 15 * math.sin(t) ** 3
        y = (12 * math.cos(t) - 4 * math.cos(2*t)
             - 2 * math.cos(3*t) - math.cos(4*t))

        pen.goto(x * scale, y * scale)

    pen.penup()

pen.goto(0, -30)
pen.color("white")
pen.write("I LOVE YOU", align="center",
          font=("Arial", 18, "bold"))

turtle.done()
