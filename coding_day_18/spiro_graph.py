import turtle as t
import random

Tim = t.Turtle()
t.colormode(255)

def random_color():
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    random_color = (r, g, b)
    return random_color

color= ["darkkhaki", "darkolivegreen", "orangered", "mediumvioletred", "orange", "mediumslateblue", "darkred"]

Tim.speed("fastest")

def spiro_graph(size_gap):
    for _ in range(int(360 / size_gap)):
        Tim.circle(100)
        Tim.color(random_color())
        Tim.setheading(Tim.heading() + size_gap)

spiro_graph(5)

Screen = t.Screen()
print(Screen)
Screen.exitonclick()