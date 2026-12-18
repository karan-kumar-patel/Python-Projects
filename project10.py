import turtle
import colorsys
screen=turtle.Screen()
screen.setup(800,700)
screen.bgcolor("black")
screen.title("neon flower burst")
t=turtle.Turtle()
t.speed(0)
t.width(2)
t.hideturtle()
h=0
for i in range(300):
    color=colorsys.hsv_to_rgb(h,1,1)
    t.pencolor(color)
    t.forward(i*2.45)
    t.left(91)
    t.circle(5,80)
    h+=0.0025
turtle.done()    