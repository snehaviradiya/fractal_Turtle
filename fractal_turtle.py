import turtle

t = turtle.Turtle()
screen = turtle.Screen()

t.speed(0)
t.hideturtle()
screen.bgcolor("black")

colors = [
    "red", "orange", "yellow",
    "green", "blue",
    "indigo", "violet"
]

for i in range(75):
    t.goto(0, 0)

    t.pencolor(colors[i % len(colors)])
    t.setheading(i * 20)

    for j in range(5):
        t.forward(120)
        t.left(120)

turtle.done()
