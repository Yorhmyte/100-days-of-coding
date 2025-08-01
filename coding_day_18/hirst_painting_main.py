import turtle as turtle_module
import random

turtle_module.colormode(255)
Tim = turtle_module.Turtle()
Tim.speed("fastest")
Tim.penup()
Tim.hideturtle()
color_list = [(202, 164, 109), (238, 240, 245), (150, 75, 49), (223, 201, 135), (52, 93, 124)]
Tim.setheading(225)
Tim.forward(300)
Tim.setheading(0)
number_of_dots = 100

for dot_count in range(1, number_of_dots + 1):
    Tim.dot(20, random.choice(color_list))
    Tim.forward(50)

    if dot_count % 10 == 0:
        Tim.setheading(90)
        Tim.forward(50)
        Tim.setheading(180)
        Tim.forward(500)
        Tim.setheading(0)

screen = turtle_module.Screen()
screen.exitonclick()