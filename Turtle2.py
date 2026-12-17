from turtle import *
import random
timmy = Turtle()
timmy.shape("classic")
timmy.color("blue","black")

timmy.forward(10)
timmy.forward(100)

timmy.color("black")
with timmy.fill():
     timmy.circle(80)
timmy.hideturtle()
timmy.forward(-300)
timmy.showturtle()
timmy.color("black")
with timmy.fill():
     timmy.circle(80)
timmy.forward(80)


color = ["red","yellow","green","blue","black","orange"]

def draw_shape():
     num_sides = 1
     for i in range(2,10):
          num_sides += 1
          timmy.color(random.choice(color))
          for i in range(num_sides):
               angle = 360 / num_sides
               timmy.forward(100)
               timmy.right(angle)
draw_shape()
screen = Screen()
screen.setup(width=800, height=600)
screen.exitonclick()