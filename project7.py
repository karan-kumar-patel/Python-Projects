import turtle
import colorsys
screen=turtle.Screen()
screen.bgcolor("black")
p=turtle.Turtle()
p.speed(0)
p.width(3)
h=0
for i in range(300):
    color=colorsys.hls_to_rgb(h,1,1)
    p.color(color)

    h+=0.01
    p.forward(i*0.8)
    p.left(59)
turtle.done()        

