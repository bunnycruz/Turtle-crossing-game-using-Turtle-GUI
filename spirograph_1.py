from turtle import *
import turtle as t
import random
timmy = Turtle()
timmy.shape("turtle")

t.colormode(255)
def random_color():
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    color = (r, g, b)
    return color

timmy.speed("fastest")
def draw_spirograph(size_of_gap):
    for i in range(int(360 / size_of_gap)):
        timmy.color(random_color())
        timmy.circle(100)
        timmy.setheading(timmy.heading()+size_of_gap)
        timmy.pensize(1)
draw_spirograph(5)
timmy.penup()
timmy.setheading(90)
timmy.forward(220)
timmy.color("black")
timmy.write(" soo easy macha \n   I am done hehehe", font=("Arial", 16, "normal"))

my_screen = Screen()
my_screen.exitonclick()