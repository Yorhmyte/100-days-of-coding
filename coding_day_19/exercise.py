from turtle import Turtle, Screen

Tim = Turtle()
screen = Screen()

def move_forward():
    Tim.forward(10)

def move_backward():
    Tim.backward(10)

def turn_left():
    Tim.left(10)

def turn_right():
    Tim.right(10)

def clear():
    Tim.clear()
    Tim.penup()
    Tim.home()
    Tim.pendown()


screen.listen()
screen.onkey(move_forward, "s")
screen.onkey(move_backward, "w")
screen.onkey(turn_left, "a")
screen.onkey(turn_right, "d")
screen.onkey(clear, "c")
screen.exitonclick()