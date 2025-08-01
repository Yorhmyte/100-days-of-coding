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
directions = [0, 90, 180, 270]
Tim.pensize(10)
Tim.speed("fastest")

for _ in range(200):
    Tim.forward(20)
    Tim.color(random_color())
    Tim.setheading(random.choice(directions))

Screen = Screen()
print(Screen)
Screen.exitonclick()