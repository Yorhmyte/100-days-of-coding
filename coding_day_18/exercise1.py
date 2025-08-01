from turtle import Turtle, Screen
import random

Timmy = Turtle()

#how to draw a dash using turtle
#for _ in range(10):
#    Timmy.forward(10)
#   Timmy.penup()
#   Timmy.forward(10)
#   Timmy.pendown()
colors = ["yellow", "red", "green", "purple", "black", "orange"]

def draw_shapes(num_sides):
    angle = 360/num_sides
    for _ in range(num_sides):
        Timmy.forward(80)
        Timmy.left(angle)

for shape_side_n in range(3, 11):
    Timmy.color(random.choice(colors))
    draw_shapes(shape_side_n)


Screen = Screen()
print(Screen)
Screen.exitonclick()
