import turtle
import random
screen=turtle.Screen()
screen.bgcolor("black")
t=turtle.Turtle()
t.speed(0)
t.hideturtle()

for i in range(100):
    x=random.randint(-300,300)
    y=random.randint(-250,250)

    t.penup()
    t.goto(x,y)
    t.pendown()

    t.dot(random.randint(2,6),"white")

turtle.done()    