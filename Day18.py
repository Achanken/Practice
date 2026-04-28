#Day 18
#Turtle Graphics, Tuples and importing modules
from turtle import Turtle
import random

timmy_the_turtle = Turtle()
#timmy_the_turtle.color("red")
#timmy_the_turtle.forward(100)
#timmy_the_turtle.right(90)

#timmy_the_turtle.forward(100)
#timmy_the_turtle.left(90)
#timmy_the_turtle.forward(100)
#timmy_the_turtle.left(90)
#timmy_the_turtle.forward(100)
#timmy_the_turtle.left(90)
#for _ in range(4):
    #timmy_the_turtle.forward(100)
    #timmy_the_turtle.left(90)


#different ways to import modules
#import turtle
#from turtle import Turtle
#e.g timmy_the_turtle = Turtle()

#from turtle import *

#import turtle as t
#for _ in range(15):
 #timmy_the_turtle.forward(10)
 #timmy_the_turtle.penup
 #timmy_the_turtle.forward(10)
 #timmy_the_turtle.pendown

colors = ["meduim aquamarine","CornflowerBlue", "DarkOrchid", "IndianRed", "DeepSkyBlue", "LightSeaGreen", "Wheat", "StateGray", "SeaGreen"]
#num_sides =10
def draw_shape(num_sides):
 angle = 360 / num_sides
 for _ in range(num_sides):
  timmy_the_turtle.forward(100)
  timmy_the_turtle(angle)

for shape_side_n in range(3,11):
 timmy_the_turtle.color(random.choice(colors))
 draw_shape(shape_side_n)
#screen = Screen()
#screen.exitonclick()