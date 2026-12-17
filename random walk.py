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
    random_color = (r, g, b)
    return random_color

directions = [0,90,180,270]
timmy.speed("fastest")
timmy.pensize(15)

for i in range(200):
    timmy.color(random_color())
    timmy.forward(30)
    timmy.setheading(random.choice(directions))
timmy.penup()

timmy.home()
timmy.left(90)
timmy.forward(100)
timmy.color("black")
timmy.pensize(5)
timmy.write("__I am done hehehe", font=("Arial", 16, "normal"))



my_screen = Screen()
my_screen.exitonclick()