from turtle import Turtle, Screen

Timmy_the_turtle = Turtle()
#Timmy_the_turtle.shape("turtle")
#Timmy_the_turtle.color("green")

for _ in range(4):
    Timmy_the_turtle.forward(400)
    Timmy_the_turtle.right(90)


#Timmy_the_turtle.backward(200)
#Timmy_the_turtle.right(90)
#Timmy_the_turtle.forward(200)
#Timmy_the_turtle.left(90)
#Timmy_the_turtle.forward(200)

Screen = Screen()
print(Screen)
Screen.exitonclick()