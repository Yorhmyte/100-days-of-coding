#from another_module import another_variable
from turtle import Turtle, Screen
#print(another_variable)
Timmy = Turtle()
print(Timmy)
Timmy.shape("turtle")
Timmy.color("blue")
Timmy.backward(200)
Timmy.right(90)
Timmy.left(180)
Timmy.forward(100)

my_screen = Screen()
print(my_screen.canvheight)
my_screen.exitonclick()