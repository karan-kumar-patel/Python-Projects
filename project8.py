import turtle
screen=turtle.Screen()
screen.bgcolor("black")
f=turtle.Turtle()
f.speed(0)
f.width(1)
f.color("red")

for i in range(36):
    f.circle(100)
    f.left(10)

f.penup()
f.goto(0,-20)
f.pendown()
f.dot(40,"yellow")

f.hideturtle()

turtle.done()