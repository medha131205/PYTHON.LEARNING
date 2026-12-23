# A small, cheerful purple flower made with Python's built-in turtle module.
import turtle


screen = turtle.Screen()
screen.setup(width=480, height=480)
screen.bgcolor("#f6efff")
screen.title("A Little Purple Flower")
screen.tracer(0)

pen = turtle.Turtle()
pen.hideturtle()
pen.speed(0)


def draw_petal(size, color, angle):
	"""Draw one rounded petal starting at the flower's center."""
	pen.penup()
	pen.goto(0, 95)
	pen.setheading(angle)
	pen.pendown()
	pen.color(color)
	pen.begin_fill()
	pen.circle(size, 60)
	pen.left(120)
	pen.circle(size, 60)
	pen.left(120)
	pen.end_fill()


# Draw the stem and two leaves.
pen.penup()
pen.goto(0, 95)
pen.setheading(-90)
pen.pensize(7)
pen.pencolor("#438b57")
pen.pendown()
pen.forward(175)
pen.pensize(1)

for direction in (145, 35):
	pen.penup()
	pen.goto(0, -5 if direction == 145 else -65)
	pen.setheading(direction)
	pen.pendown()
	pen.color("#58a96b", "#77c982")
	pen.begin_fill()
	pen.circle(28, 65)
	pen.left(115)
	pen.circle(28, 65)
	pen.end_fill()

# Layer softly varied petals around the center.
petal_colors = ("#9b59d0", "#ad6be0", "#b67ce5", "#8e4fc5")
for index in range(12):
	draw_petal(34, petal_colors[index % len(petal_colors)], index * 30)

# Golden center and a few tiny highlights.
pen.penup()
pen.goto(0, 91)
pen.dot(20, "#ffd166")
pen.goto(-4, 97)
pen.dot(4, "#fff1a8")

screen.update()
turtle.done()






