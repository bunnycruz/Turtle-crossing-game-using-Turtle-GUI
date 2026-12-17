from turtle import Turtle, Screen

timmy = Turtle()
timmy.shape("turtle")
timmy.color("red")
for i in range(4):
    timmy.forward(100)
    timmy.left(90)
timmy.shape("arrow")
for i in range(4):
    timmy.right(90)
    timmy.forward(100)
timmy.shape("square")
for i in range(8):
    timmy.color("blue")
    timmy.right(45)
    timmy.forward(100)
    timmy.left(90)
for i in range(8):
    timmy.color("blue")
    timmy.left(135)
    timmy.forward(100)
    timmy.right(90)

screen = Screen()
screen.setup(width=800, height=600)
screen.exitonclick()