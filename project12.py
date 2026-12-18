import turtle
import math
import time
#screen setup
screeen=turtle.Screen()
screeen.setup(width=900,height=900)
screeen.bgcolor("black")
screeen.title("LODE HANUMAN")
screeen.tracer(0)
t=turtle.Turtle()
t.hideturtle()
t.speed(0)
t.pensize(3)
#funtions
def move(x,y):
    t.penup()
    t.goto(x,y)
    t.pendown()
def line(x1,y1,x2,y2,color="orange",width=3):
    t.color(color)
    move(x1,y1) 
    t.goto(x2,y2)


def polygon(points,fill,outline="orange",width=3):
    t.color(outline)
    t.fillcolor(fill)   
    t.pensize(width)
    move(points[0][0],points[0][1])
    t.begin_fill()
    for x,y in points[1:]:
        t.goto(x,y)

    t.goto(points[0][0],points[0][1])
    t.end_fill()
           
